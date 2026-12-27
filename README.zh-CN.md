<p align="center">
  <img src="docs/brand.svg" alt="Product Film Director" width="720">
</p>

<h1 align="center">给你的 AI Agent 配一位产品影片导演。</h1>
<p align="center">把真实产品流程拍成一支有故事的宣传片。先试拍最难的 15 秒，交付前再逐帧排查闪烁。</p>
<p align="center"><img src="docs/capabilities.svg" alt="Agent Skills · Remotion · 4K Export · Frame QA · MIT" width="450"></p>
<p align="center"><a href="README.md">English</a> · <a href="#快速开始">快速开始</a> · <a href="#完整作品">看成片</a> · <a href="#防闪烁">防闪烁</a></p>

<p align="center">
  <img src="https://github.com/user-attachments/assets/401a187e-d754-4553-8632-e0f3aedaef98" width="720" height="406" alt="12 秒无声精选，项目经历进入邮件，纸飞机飞过台账">
</p>

## 快速开始

在产品项目根目录运行以下命令，需要 Node.js 和 Git。[分镜策划](references/direction.md)无需安装视频渲染工具。

```sh
npx skills add BIGBEAR-cjx/product-film-director
```

按提示选择工具和安装范围。想跨项目使用，可在命令末尾加 `-g`。也可以 [下载 v1.1.0 ZIP](https://github.com/BIGBEAR-cjx/product-film-director/releases/download/v1.1.0/product-film-director.zip)，将解压后的整个文件夹放进下方的[技能目录](#安装选项)。

**打开新会话，复制这段话试用。** Codex 用 `$product-film-director`，Claude Code 用 `/product-film-director`。

```text
使用 product-film-director 阅读当前项目。
选一个真实用户任务，写出三个不同的开场，
推荐一个招牌转场，并说明原因。暂不渲染。
```

看到基于你产品真实功能的开场和转场建议，就可以继续做分镜。若 Agent 没有识别技能，请检查目录中是否包含 SKILL.md，再显式调用一次。

## 为什么用它

- **把产品价值拍出来。** 从一个人的任务出发，选一条线索串起需求、操作和结果。每支片按自己的品牌重新设计。
- **先验证最难的镜头。** 先做一段 15 秒样片，确认镜头怎么移动、文字能否读清、人物动作是否自然，再扩成全片。
- **让动作和声音对齐。** 每个字符和键盘声共用帧号，鼠标在按钮前减速，关键结果出现时给音乐留出停顿。
- **在发布前拦下坏帧。** 工具会独立渲染两次，重绘有差异的帧，最后解码检查 MP4。

### 同一个 Skill，两种故事

| [EasyReferral](#easyreferral) | [EviHire](#evihire) |
| :---: | :---: |
| ![纸飞机串起推荐进度](https://github.com/user-attachments/assets/7fa1d95f-e71a-4058-a659-4248b86ffc2b) | ![从代码贡献到邀请邮件](https://github.com/user-attachments/assets/a1a06ba1-8388-496c-949f-f7d3df47c5f8) |
| 纸飞机串起推荐进度 | 从代码贡献到邀请邮件 |

## 完整作品

点击播放并打开声音，听听转场和配乐如何配合。[作品页与 4K 母版](https://github.com/BIGBEAR-cjx/product-film-director/releases/tag/showcase-v1)

### EasyReferral

**中文 · 69.5 秒 · 插画动画** · [下载 4K](https://github.com/BIGBEAR-cjx/product-film-director/releases/download/showcase-v1/EasyReferral-4K.mp4)

从「我入职啦！」倒回三周前。留意 **00:41**，黄色标签从推荐包飞进邮件，带着林夏的项目经历回答了雇主开场的问题。

https://github.com/user-attachments/assets/456c0bca-087b-4c57-b66a-50655829b0f1

### EviHire

**英文 · 71 秒 · 产品界面与人物动画** · [下载 4K](https://github.com/BIGBEAR-cjx/product-film-director/releases/download/showcase-v1/EviHire-4K.mp4)

一句招聘需求，最后变成一次视频面试。留意 **00:34**，候选人的代码贡献从证据卡移进邀请邮件，成了联系他的具体理由。

https://github.com/user-attachments/assets/c9f996e3-a377-4708-8838-79c2a59e1186

*这两支作品是提炼本 Skill 的制作案例。人物和业务情节为虚构演示，视频无需随 Skill 下载。*

## 防闪烁

**一帧只持续 33 毫秒。** 在 30 fps 视频里，每秒抽一张截图，可能刚好错过头像或按钮消失的瞬间。

![早期样片同帧对照。左侧缺少头像、授权按钮或工作经历，右侧为修复结果。](https://github.com/user-attachments/assets/a827b9e8-e33a-4f3b-b303-d942b014a1f3)

*早期样片，左侧为异常帧，右侧为同一时刻的修复画面。*

| EasyReferral 完整版 V2 的一次 1080p 导出 | 结果 |
| --- | ---: |
| 独立渲染 | 2 轮 |
| 逐帧比较 | 2,085 对 |
| 初次不一致，已单独重绘 | 27 帧 |
| 重绘复核后仍不一致 | 0 帧 |

另一次 4K 导出中，两轮只差第 217 帧。重绘确认后才继续编码。以上是个案，无法据此推算检出率。

**双重渲染 → 对比无损帧 → 单独重绘 → 编码 → 解码复查。** 每帧至少需要两份一致的有效图像。最多额外重绘四次，不用邻帧替代。解码后再检查连续三帧中突然变化又恢复的区域。有疑点时保留 `candidate.mp4` 供复查。

同样的错误可能出现两次，灰度缩图也可能漏掉微小的色彩变化。交付前仍需看完整片。[查看校验方法](references/quality.md)

## 从需求到成片

**理解产品 → 选择创意 → 绘制分镜 → 制作样片 → 复看精剪 → 交付与验收**

![同一笔金额从收据进入报销单，最后出现在审批结果里。](docs/storyboard.svg)

报销产品可以跟随一笔 84.20 美元的费用，看它从收据进入报销单，最终获得批准。换成你的产品，这条线索可能是一段代码、一张订单或一条留言。

## 直接复制使用

**从零做一支宣传片**

```text
使用 product-film-director 为当前产品制作一支
60–75 秒的中文宣传片。先给三个创意方向，
等我选定后，先试做最难的 15 秒。
```

**从公开网址策划**

```text
使用 product-film-director 分析 https://example.com
面向海外用户，设计一支英文发布片。
核对品牌与真实功能，列出还需要的素材。
```

**改进已有影片**

```text
使用 product-film-director 复看我提供的影片。
按时间点分析运镜、转场、音乐和叙事，
基于可编辑工程另存一版，逐帧检查后再交付。
```

## 使用条件与常见问题

**装完就能生成 MP4 吗？** 策划只需要能读取指南和产品资料的 Agent。制作动画还需要可编辑工程、素材和执行命令的环境。附带脚本负责渲染已有的 Remotion 合成，检查通过后输出 `film.mp4`、`frames.json` 和 `qa.json`。

**需要付费吗？** Skill 按 MIT 许可免费提供。模型、素材授权、音频生成和其他工具可能另行收费。可沿用你有权使用的素材。

**只有视频、没有源码呢？** 支持视频理解的 Agent 可以按时间点给出建议。精确调整 UI 动画或原生导出 4K 通常需要可编辑工程。

## 安装选项

[Skills CLI](https://github.com/vercel-labs/skills) 的安装结果取决于工具、版本和权限。其他 Agent 也可以直接读取 [SKILL.md](SKILL.md) 和关联指南。

<details>
<summary>手动安装与更新</summary>

选择一个新目录。已有同名 Skill 时，先保留本地修改，不要重复安装。

```sh
# Codex / Gemini CLI / OpenCode / GitHub Copilot
S="$HOME/.agents/skills/product-film-director"

# Claude Code
# S="$HOME/.claude/skills/product-film-director"

git clone https://github.com/BIGBEAR-cjx/product-film-director.git "$S"
```

仅对通过 Git 克隆的安装，在确认没有未保存的改动后可运行 `git -C "$S" pull --ff-only`

</details>

<details>
<summary>各工具的兼容性与官方安装路径</summary>

| 工具 | 个人技能目录 |
| --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | <code>~/.agents/skills/</code> |
| [Claude Code](https://code.claude.com/docs/en/skills) | <code>~/.claude/skills/</code> |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | <code>~/.agents/skills/</code> 或 <code>~/.gemini/skills/</code> |
| [OpenCode](https://opencode.ai/docs/skills/) | <code>~/.agents/skills/</code> 或 <code>~/.claude/skills/</code> |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) | <code>~/.agents/skills/</code> 或 <code>~/.copilot/skills/</code> |

已实测 Codex CLI 识别和 Claude Code 目录安装。其余路径依据上表官方文档整理，具体行为受版本、权限和云端环境影响。Python 和 Node.js 脚本可以独立运行。

</details>

<details>
<summary>运行可选的渲染工具和回归测试</summary>

在可信的 React 工程中安装版本一致的 <code>remotion</code>、<code>@remotion/bundler</code> 和 <code>@remotion/renderer</code>。另需 Python 3.10+、Node.js、Chrome、支持 libx264 的 FFmpeg 和 ffprobe。已在 macOS、Node 24 和 Remotion 4.0.551 下测试。必要时用 <code>CHROME</code> 指定浏览器路径。

先从影片项目根目录设置 <code>S</code> 为实际 Skill 路径。在影片项目中运行，按实际情况替换入口、合成 ID 和混音文件。使用新的输出目录，并为三套 PNG 序列预留空间。

```sh
S="$PWD/.agents/skills/product-film-director"
python3 -m venv "$S/.venv"
PY="$S/.venv/bin/python"
"$PY" -m pip install -r "$S/requirements.txt"
"$PY" "$S/scripts/test_film.py" -v
"$PY" "$S/scripts/film.py" film.jsx Launch render/v1 --audio mix.wav
```

**不传 `--audio` 会生成静音视频**，即使合成中有音频。请提供与影片等长的混音。渲染器适用于不透明、恒定帧率的 SDR 画面。

如果原工程是 1920 × 1080，下面的命令会按 3840 × 2160 重新渲染，复用定稿版的 AAC 音轨，并按相同时间线核对画面。

```sh
"$PY" "$S/scripts/film.py" film.jsx Launch render/v1-4k \
  --scale 2 --audio render/v1/film.mp4 --reference render/v1/film.mp4
```

检查通过后得到 `film.mp4`、`frames.json` 和 `qa.json`。产品素材、字体和授权音频需自行准备。

</details>

[创意与镜头](references/direction.md) · [动画与声音](references/motion.md) · [MIT 许可](LICENSE)
