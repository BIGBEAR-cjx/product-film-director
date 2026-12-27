# Product Film Director

[English](README.md) · [MIT 许可](LICENSE)

一个面向软件产品宣传片的 Codex Skill。从真实用户任务出发，设计分镜、运镜、连续转场和音效，交付前检查画面有没有闪烁或缺块。

## 安装和使用

在终端运行以下命令。已有同名 Skill 时，先保留本地改动，避免覆盖。

```sh
S="${CODEX_HOME:-$HOME/.codex}/skills/product-film-director"
git clone https://github.com/BIGBEAR-cjx/product-film-director.git "$S"
```

在产品项目中打开新的 Codex 会话，按需选择任务。

> 用 $product-film-director 分析当前产品，提出三个宣传片创意方向，推荐一个能体现产品价值的招牌镜头。先讨论，暂不制作。

> 用 $product-film-director 把已确认的分镜做成 15 秒动态样片，重点验证连续转场、鼠标轨迹和音画同步。

> 用 $product-film-director 从已批准的 1080p 工程重新渲染 4K，保留原音轨。双重渲染并检查最终 MP4，列出重绘帧和未验证事项。

## 防闪烁机制

在 30 fps 视频里，头像消失一帧只持续约 33 毫秒。每秒抽一张截图很容易漏掉。

- 两个独立浏览器分别输出完整的无损 PNG 序列。
- 对缺失、损坏、透明或不一致的帧，按原帧号最多再绘制四次。每帧至少有两份有效结果一致才允许编码。
- 成片解码后，逐帧对照源图，并检查相邻三帧的突变回跳。发现疑点时保留候选文件，供人工复查。

两轮渲染可能复现相同错误。缩小后的灰度检查也可能漏掉细小或仅色相变化的异常，交付前仍需完整复看。

## 可选的渲染工具

只做策划无需安装渲染依赖。已有可信的 Remotion 工程时，准备好 Python 3.10+、Node.js、Chrome、支持 libx264 的 FFmpeg 和 ffprobe。工具从影片项目读取 React 和 Remotion 依赖。仓库不包含产品工程、音乐或人物素材。

```sh
S="${CODEX_HOME:-$HOME/.codex}/skills/product-film-director"
python3 -m venv "$S/.venv"
"$S/.venv/bin/python" -m pip install -r "$S/requirements.txt"
"$S/.venv/bin/python" "$S/scripts/test_film.py" -v
```

从影片项目目录运行，按实际情况替换入口、合成 ID 和等长混音。输出目录必须是新目录，预留三套 PNG 的空间。

```sh
"$S/.venv/bin/python" "$S/scripts/film.py" film.jsx Launch render/v1 --audio mix.wav
```

**不传 `--audio` 会生成静音视频**，即使合成中有音频。默认适用不透明、恒定帧率的 SDR 画面。

[创意与镜头](references/direction.md) · [动画与声音](references/motion.md) · [防闪烁与交付](references/quality.md)
