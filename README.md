# Product Film Director

**An Agent Skill for turning real product workflows into launch films, from the first storyboard to frame-by-frame flicker checks.**

[简体中文](README.zh-CN.md) · [EviHire](#evihire) · [EasyReferral](#easyreferral) · [Install](#install) · [MIT](LICENSE)

![12-second silent reel showing a code contribution moving into an email, a paper plane tracing a referral and a candidate waving on a call.](https://github.com/user-attachments/assets/3548a534-ef3c-4ef2-b0f2-6d545535af0c)

## Featured films

Two recruiting products, two visual styles. Press play and unmute to hear the original scores and the sound of each interaction.

### EviHire

**English · 71 seconds · UI and character animation** · [Showcase](https://github.com/BIGBEAR-cjx/product-film-director/releases/tag/showcase-v1) · [Download 4K](https://github.com/BIGBEAR-cjx/product-film-director/releases/download/showcase-v1/EviHire-4K.mp4)

A hiring brief leads to a video interview. Watch **00:34** as a code contribution travels from the candidate’s profile into an email, giving the recruiter a specific reason to reach out.

https://github.com/user-attachments/assets/c9f996e3-a377-4708-8838-79c2a59e1186

### EasyReferral

**Chinese · 69.5 seconds · Illustrated motion** · [Showcase](https://github.com/BIGBEAR-cjx/product-film-director/releases/tag/showcase-v1) · [Download 4K](https://github.com/BIGBEAR-cjx/product-film-director/releases/download/showcase-v1/EasyReferral-4K.mp4)

“I got the job!” takes us back three weeks to a link in a group chat. At **00:41**, a yellow label carries the candidate’s project experience into the referral email, answering the employer’s opening question.

https://github.com/user-attachments/assets/456c0bca-087b-4c57-b66a-50655829b0f1

*These films informed the design of this skill. They use fictional characters and scenarios. Installing the skill does not download the videos.*

## How the story works

Product Film Director is an [Agent Skill](https://agentskills.io/specification) for founders, designers and developers making software demos. It guides your agent through the story, camera moves, sound cues and edits. The included Remotion tools can render an existing composition, check the exported MP4 and flag frames that need review.

![Storyboard example. The same highlighted $84.20 moves from a receipt to an expense claim and then to an approval record.](docs/storyboard.svg)

**One amount, three shots.** In this storyboard for an expense app, the camera follows $84.20 from the receipt into the claim. When approval arrives, the viewer already knows which expense cleared. The same principle works with a line of code, a booking or a customer request.

## What you get

| Start with | Ask your agent to | Get |
| --- | --- | --- |
| A product repo or public demo | Verify one user journey and find the moment that proves its value | Creative directions and a shot-by-shot storyboard |
| A storyboard | Animate the hardest 15 seconds first | A test of the transition, cursor, typing and sound before committing to a full film |
| A rough cut | Review where viewers lose the thread | Timestamped edits for pacing, camera movement and continuity |
| An approved Remotion project | Render at the target resolution and check every frame | An MP4 and two JSON reports when checks pass |

Planning needs only an agent that can read the guides. Producing a film also requires access to the project, tools and assets. The guides are in Simplified Chinese. Request the output language you want.

## Install

Choose **one** location per agent. These shell commands install the skill for your user account. If the destination already exists, preserve local edits before updating.

**Codex, Gemini CLI, OpenCode and GitHub Copilot** can share this directory in local environments that support it.

```sh
S="$HOME/.agents/skills/product-film-director"
git clone https://github.com/BIGBEAR-cjx/product-film-director.git "$S"
```

**Claude Code** uses a separate personal directory.

```sh
S="$HOME/.claude/skills/product-film-director"
git clone https://github.com/BIGBEAR-cjx/product-film-director.git "$S"
```

Start a new session in your product project. Use `$product-film-director` in Codex or `/product-film-director` in Claude Code. Other clients can select skills from a task description.

> Use product-film-director to plan a 60-second launch film in English. Check the real workflow, pitch three openings and show how one visual detail could connect the shots. Stop at the storyboard.

**Other agents:** If your tool can read files, point it to [SKILL.md](SKILL.md) and its linked guides. Keep the directory intact. File access alone does not give the agent a terminal, a browser or audio generation.

<details>
<summary>Compatibility and official installation paths</summary>

| Client | Personal skill directory |
| --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | <code>~/.agents/skills/</code> |
| [Claude Code](https://code.claude.com/docs/en/skills) | <code>~/.claude/skills/</code> |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | <code>~/.agents/skills/</code> or <code>~/.gemini/skills/</code> |
| [OpenCode](https://opencode.ai/docs/skills/) | <code>~/.agents/skills/</code> or <code>~/.claude/skills/</code> |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) | <code>~/.agents/skills/</code> or <code>~/.copilot/skills/</code> |

Local discovery was tested in Codex CLI. Other entries reflect the linked documentation. Client versions, permissions and cloud environments differ. The Python and Node scripts run independently of the agent.

</details>

## How the flicker checks work

At 30 fps, a missing avatar can disappear and return in **33 milliseconds**. Sampling one frame per second can miss it entirely.

In one 69.5-second 4K export, two independent renders disagreed on **one of 2,085 frames**. Frame 217 had a missing region. A fresh render matched the intact frame before encoding. This is a production example, not a detection-rate estimate.

1. **Render twice.** Separate browser runs produce two lossless PNG sequences.
2. **Redraw only disputed frames.** Missing, corrupt, transparent or differing frames get up to four fresh attempts. Each frame needs two identical valid results. A neighboring frame is never substituted.
3. **Check the MP4.** Decode every frame, compare it with the checked source and look for changes that reverse one frame later. A flagged encode stays in `candidate.mp4` for inspection.

The last check uses downscaled grayscale images. Tiny defects, color-only changes and consistent mistakes can escape detection. Review flagged moments and watch the final cut at normal speed.

<details>
<summary>Run the optional renderer and regression tests</summary>

Use a trusted React project with matching versions of <code>remotion</code>, <code>@remotion/bundler</code> and <code>@remotion/renderer</code>. You also need Python 3.10+, Node.js, Chrome, FFmpeg with libx264 and ffprobe. Tested on macOS with Node 24 and Remotion 4.0.551. Set <code>CHROME</code> to the browser executable if needed.

Keep <code>S</code> set to your installation path. Run from your film project, replacing the entry, composition ID and mix. Choose a new output directory with space for three PNG sequences.

```sh
python3 -m venv "$S/.venv"
"$S/.venv/bin/python" -m pip install -r "$S/requirements.txt"
"$S/.venv/bin/python" "$S/scripts/test_film.py" -v
"$S/.venv/bin/python" "$S/scripts/film.py" film.jsx Launch render/v1 --audio mix.wav
```

**Omitting `--audio` produces a silent film**, even if the composition has sound. Supply a finished, full-length mix. The renderer expects opaque, constant-frame-rate SDR footage.

To render a 1920 × 1080 composition at 3840 × 2160 with the approved cut's AAC track and identical timeline, run

```sh
"$S/.venv/bin/python" "$S/scripts/film.py" film.jsx Launch render/v1-4k \
  --scale 2 --audio render/v1/film.mp4 --reference render/v1/film.mp4
```

Successful outputs include `film.mp4`, `frames.json` and `qa.json`. Bring your own product assets, fonts and authorized audio.

</details>

[Directing guide](references/direction.md) · [Motion and sound](references/motion.md) · [Render checks](references/quality.md)
