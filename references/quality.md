# 防闪烁与交付

## 判定顺序

一次内推产品的样片里，头像、授权按钮、工作经历与技能标签分别消失过一至四帧。单看每秒一张图会漏掉。一次完整精剪中两轮有 27 帧不一致，最终 4K 导出也曾在第 217 帧出现局部缺块。数字只说明为什么要检查，不能作为以后影片的通过标准。

1. 先确认闪烁在独立 MP4、本地播放器、A/B 页面还是源 PNG 中。定位秒数与从零起的帧号，检查前后至少三帧。关注静态区域、渐隐交接、分层遮挡、压缩前后和移动端缩放。
2. 让同一帧可重复计算。动画依赖当前帧，冻结数据和随机种子，本地加载字体与素材，等字体、图片和视频就绪。对纯 UI 可在场景根节点使用 key={frame} 强制重绘，字体样式保持挂载。避免逐帧销毁媒体解码器。浏览器按完整帧绘制，禁用局部栅格和 GPU 的设置适用于这些 2D 案例。WebGL 另行验证或先预渲染。
3. 每次导出使用新目录、同一套固定代码和参数。两个独立浏览器用不同并发数各出一套无损 PNG。检查编号、解码、尺寸和不透明度。相同帧号必须至少得到两份一致的有效图像。缺帧、损坏、透明缺块或两轮不一致时对原帧号独立重绘，最多再试四次。仍无法确认则停止编码，降低并发、排查资源或修正场景后重跑。不得复制邻帧、只修预览或直接复用受污染的帧目录。
4. 两轮相同也可能同时画错。解码成片逐帧对照源图，并检查相邻三帧的局部突变回跳。重点对静态头像、关键字、按钮等按可见区间做区域检查，核对转场的首尾、连续缺失和长停留。手工复看所有疑点，分清人物眨眼、刻意硬切与异常跳帧。编码后才出问题时检查帧率转换、色彩标记和压缩设置。
5. 只导出更高分辨率时，从原合成放大渲染，帧率和动作不变，复用批准的原音轨。核对时长、帧数、尺寸、音频流哈希、响度、播放和画面对应。发给用户前明确体现通过项与未验证项。

## 自带工具

适用于不透明 SDR、恒定帧率、单一 Remotion 合成，音频另传。透明叠加或 HDR 工程保留其渲染流程，按目标格式调整透明度和色彩判据。不要自动把透明素材铺黑。脚本不读取合成内音频，不传 --audio 会得到静音视频。

在影片项目目录运行。需要项目内版本一致的 remotion、@remotion/bundler、@remotion/renderer 及 React，Node、Chrome、FFmpeg、ffprobe 和 Python 3.10+ 的 Pillow、NumPy。已用 Remotion 4.0.551、Node 24 和 macOS Chrome 测试。CHROME 可指定浏览器路径。缺 Python 包时使用独立虚拟环境，例如 uv run --with pillow --with numpy python 替代 python。检查磁盘足以容纳三套帧序列。不要修改产品仓库依赖。

下面的 S 指向本 Skill 实际目录。入口文件、合成 ID、音频和输出名均需换成项目实际值。音轨需与画面等长，AAC 直接复制，其余转 AAC。--reference 只适合时间线和画面内容相同的获批版本。--scale 2 用于 1920 × 1080 合成输出 3840 × 2160。

```sh
# 若按 README 安装到其他目录，请把 S 设为实际路径。
S="$HOME/.agents/skills/product-film-director"
python "$S/scripts/film.py" film.jsx Launch render/rev1 --audio mix.wav
python "$S/scripts/film.py" film.jsx Launch render/rev1-4k --scale 2 --audio render/rev1/film.mp4 --reference render/rev1/film.mp4
```

film.py 调用 render.cjs，保留 A、B、redraw 和 checked。frames.json 记录重绘帧及次数。编码后由 audit.py 检查，成功输出 film.mp4 和 qa.json。有疑点时保留 candidate.mp4，不自动当作通过。可单独复查已有工程。下面从 film.py 的输出目录运行，按实际路径替换参数。只在要求音轨时添加 --require-audio。

```sh
python "$S/scripts/audit.py" film.mp4 frames.json checked report.json
ffmpeg -v error -i film.mp4 -map 0:a:0 -c:a copy -f hash -hash sha256 -
ffmpeg -i film.mp4 -af ebur128=peak=true -f null -
```

其他工程可手工提供同格式的 frames.json，示例为 {"count":2085,"fps":30,"width":3840,"height":2160}。checked 内文件名为 element-0000.png 起，补零位数等于末帧号的位数。qa.json 中 reversal 标记异常回跳，encode 标记解码图与源帧差异，reference 标记与批准影片差异。检测按比例缩至长边不超过 960 的灰度帧，阈值是筛查手段，微小或纯色相变化可能漏检。对标记逐一复看，判断误报需留证，不能为通过而放宽阈值。修正画面后重新导出。

在技能目录执行 python scripts/test_film.py -v 可离线复测缺失、损坏、透明、图层缺失、无法达成一致和重复渲染同一错误等情形。
