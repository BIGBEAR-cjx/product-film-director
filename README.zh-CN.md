# Product Film Director

**让 AI Agent 把真实产品流程拍成一支宣传片，从分镜设计到逐帧防闪烁检查。**

[English](README.md) · [EasyReferral](#easyreferral) · [EviHire](#evihire) · [安装](#安装) · [MIT 许可](LICENSE)

![12 秒无声精选。项目经历进入推荐邮件，纸飞机飞过内推台账，候选人在面试中挥手。](https://github.com/user-attachments/assets/3548a534-ef3c-4ef2-b0f2-6d545535af0c)

## 完整作品

两支作品使用同一套导演方法，分别用插画和写实风格讲述招聘故事。点击播放，打开声音听原创配乐与交互音效。

### EasyReferral

**中文 · 69.5 秒 · 插画动画** · [作品页](https://github.com/BIGBEAR-cjx/product-film-director/releases/tag/showcase-v1) · [下载 4K](https://github.com/BIGBEAR-cjx/product-film-director/releases/download/showcase-v1/EasyReferral-4K.mp4)

从「我入职啦！」倒回三周前。留意 **00:41**，黄色标签从推荐包飞进邮件，带着林夏的项目经历回答了雇主开场的问题。

https://github.com/user-attachments/assets/456c0bca-087b-4c57-b66a-50655829b0f1

### EviHire

**英文 · 71 秒 · 产品界面与人物动画** · [作品页](https://github.com/BIGBEAR-cjx/product-film-director/releases/tag/showcase-v1) · [下载 4K](https://github.com/BIGBEAR-cjx/product-film-director/releases/download/showcase-v1/EviHire-4K.mp4)

一句招聘需求，最后变成一次视频面试。留意 **00:34**，候选人的代码贡献从证据卡移进邀请邮件，成了联系他的具体理由。

https://github.com/user-attachments/assets/c9f996e3-a377-4708-8838-79c2a59e1186

*这两支作品是提炼本 Skill 的制作案例。人物和业务情节为虚构演示，视频无需随 Skill 下载。*

## 导演方法

这套 [Agent Skill](https://agentskills.io/specification) 面向想自己制作产品宣传片的创始人、设计师和开发者。它指导 Agent 选择故事、设计分镜、安排运镜和声音。已有 Remotion 工程时，还能用随附脚本渲染成片，找出需要复查的异常帧。

![报销产品分镜示例。同一笔 84.20 美元从收据进入报销单，最后出现在审批结果中。](docs/storyboard.svg)

**一笔金额，三个镜头。** 假设你要介绍一款报销工具。镜头跟着收据上的 84.20 美元移动，看着它填进报销单，最后在审批结果里再次出现。观众一眼就知道哪笔钱批下来了。换成你的产品，这条线索可以是一段代码、一张订单或一条客户留言。

## 你能用它做什么

| 你手上有 | 让 Agent 做什么 | 你会得到 |
| --- | --- | --- |
| 产品仓库或演示网站 | 核实真实流程，找到最能证明产品价值的一幕 | 创意方向和逐镜分镜 |
| 已确认的分镜 | 先做最难的 15 秒 | 能直接判断转场、鼠标、打字和声音是否自然的样片 |
| 第一版视频 | 找出观众容易跟丢的地方 | 带时间点的运镜、剪辑和节奏修改建议 |
| 已定稿的 Remotion 工程 | 按目标分辨率重新渲染，检查每一帧 | 检查通过后的 MP4 和两份 JSON 报告 |

只做策划，Agent 能读取指南就可以开始。制作成片还需要工程、素材和工具权限。指南以中文编写，脚本和成片的语言可以自行指定。

## 安装

按你使用的工具选择一个位置。以下命令适用于 macOS 和 Linux。如果已有同名 Skill，先保留本地修改，避免重复安装。

**Codex、Gemini CLI、OpenCode 和 GitHub Copilot** 在支持该目录的本地环境中可共用一份安装。

```sh
S="$HOME/.agents/skills/product-film-director"
git clone https://github.com/BIGBEAR-cjx/product-film-director.git "$S"
```

**Claude Code** 使用自己的个人技能目录。

```sh
S="$HOME/.claude/skills/product-film-director"
git clone https://github.com/BIGBEAR-cjx/product-film-director.git "$S"
```

在产品项目中打开新会话。Codex 用 `$product-film-director`，Claude Code 用 `/product-film-director`。也可以直接描述任务，让支持自动匹配的 Agent 选择技能。

> 用 product-film-director 为当前产品策划一支 60 秒的中文宣传片。先核实真实功能，提出三种开场，选出一条能贯穿全片的视觉线索。先给我看分镜，暂不渲染。

**其他 Agent** 如果能读本地文件，可以让它读取 [SKILL.md](SKILL.md) 和其中引用的指南。请保留完整目录。能读取指南，不代表它能执行命令、打开浏览器或生成音频。

<details>
<summary>各工具的兼容性与官方安装路径</summary>

| 工具 | 个人技能目录 |
| --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | <code>~/.agents/skills/</code> |
| [Claude Code](https://code.claude.com/docs/en/skills) | <code>~/.claude/skills/</code> |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | <code>~/.agents/skills/</code> 或 <code>~/.gemini/skills/</code> |
| [OpenCode](https://opencode.ai/docs/skills/) | <code>~/.agents/skills/</code> 或 <code>~/.claude/skills/</code> |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) | <code>~/.agents/skills/</code> 或 <code>~/.copilot/skills/</code> |

已在 Codex CLI 实测本地技能识别。其他工具的路径依据上表官方文档整理，具体行为受版本、权限和云端环境影响。Python 和 Node.js 脚本可以独立运行。

</details>

## 防闪烁机制

在 30 fps 视频里，头像消失一帧只持续约 **33 毫秒**。每秒抽一张截图，很容易错过。

一次 69.5 秒的 4K 导出中，两轮渲染的 **2,085 帧里只有 1 帧不一致**。第 217 帧出现局部缺块。脚本单独重绘这一帧，确认结果与完整画面一致后才继续编码。这是一次实际制作记录，不能据此推算检出率。

1. **渲染两次。** 两个独立浏览器分别输出完整的无损 PNG 序列。
2. **只重绘异常帧。** 对缺失、损坏、透明或不一致的帧，按原帧号最多再绘制四次。每帧至少有两份有效结果完全一致才允许编码，不拿相邻帧填补。
3. **复查导出的 MP4。** 解码每一帧，对照源图，再检查连续三帧中突然变化又恢复的区域。有疑点时保留 `candidate.mp4` 供复查。

最后一步使用缩小的灰度图，可能漏掉细小变化、纯色相差异或两轮都出现的相同错误。交付前仍需看完影片并复核异常点。

<details>
<summary>运行可选的渲染工具和回归测试</summary>

在可信的 React 工程中安装版本一致的 <code>remotion</code>、<code>@remotion/bundler</code> 和 <code>@remotion/renderer</code>。另需 Python 3.10+、Node.js、Chrome、支持 libx264 的 FFmpeg 和 ffprobe。已在 macOS、Node 24 和 Remotion 4.0.551 下测试。必要时用 <code>CHROME</code> 指定浏览器路径。

保留安装时的 <code>S</code> 变量。在影片项目中运行，按实际情况替换入口、合成 ID 和混音文件。使用新的输出目录，并为三套 PNG 序列预留空间。

```sh
python3 -m venv "$S/.venv"
"$S/.venv/bin/python" -m pip install -r "$S/requirements.txt"
"$S/.venv/bin/python" "$S/scripts/test_film.py" -v
"$S/.venv/bin/python" "$S/scripts/film.py" film.jsx Launch render/v1 --audio mix.wav
```

**不传 `--audio` 会生成静音视频**，即使合成中有音频。请提供与影片等长的混音。渲染器适用于不透明、恒定帧率的 SDR 画面。

如果原工程是 1920 × 1080，下面的命令会按 3840 × 2160 重新渲染，复用定稿版的 AAC 音轨，并按相同时间线核对画面。

```sh
"$S/.venv/bin/python" "$S/scripts/film.py" film.jsx Launch render/v1-4k \
  --scale 2 --audio render/v1/film.mp4 --reference render/v1/film.mp4
```

检查通过后得到 `film.mp4`、`frames.json` 和 `qa.json`。产品素材、字体和授权音频需自行准备。

</details>

[创意与镜头](references/direction.md) · [动画与声音](references/motion.md) · [防闪烁与交付](references/quality.md)
