<p align="center">
  <img src="docs/brand.svg" alt="Product Film Director" width="720">
</p>

<h1 align="center">Give your AI agent a film director.</h1>
<p align="center">Turn a product workflow into a launch film. Test the hardest 15 seconds first. Check every frame before delivery.</p>
<p align="center"><img src="docs/capabilities.svg" alt="Agent Skills · Remotion · 4K Export · Frame QA · MIT" width="450"></p>
<p align="center"><a href="README.zh-CN.md">简体中文</a> · <a href="#quick-start">Quick start</a> · <a href="#films">Films</a> · <a href="#frame-checks">Frame checks</a></p>

<p align="center">
  <img src="https://github.com/user-attachments/assets/401a187e-d754-4553-8632-e0f3aedaef98" width="720" height="406" alt="12-second silent reel showing a profile detail moving into an email and a paper plane tracing a referral">
</p>

## Quick start

Copy the full command and run it in your product repo with Node.js and Git. You can [plan a film](references/direction.md) before installing any video tools.

```sh
npx skills add BIGBEAR-cjx/product-film-director
```

Choose your agent and scope if prompted. Add `-g` to install across projects. Prefer a ZIP? [Download v1.1.0](https://github.com/BIGBEAR-cjx/product-film-director/releases/download/v1.1.0/product-film-director.zip) and place the extracted folder in your [agent’s skills directory](#installation-options).

**Start a new session and try this prompt.** Invoke the skill with `$product-film-director` in Codex or `/product-film-director` in Claude Code.

```text
Use product-film-director to
read this project. Pick a
real workflow. Pitch three
openings and one signature
transition. Explain your
pick. Stop before rendering.
```

Look for three openings grounded in your product. If the agent misses the skill, check the installed folder for SKILL.md and invoke it by name.

## Why use it?

- **Show what changes for the user.** Follow one task from problem to outcome. Give each product its own visual language.
- **Test the hardest shot first.** Try 15 seconds of camera movement, typography and character animation before committing to the full cut.
- **Make motion feel real.** Share frame numbers between keystrokes and sounds, ease into clicks and leave a beat for the result.
- **Catch missing frames before release.** Render twice, redraw discrepancies and check the decoded MP4.

### Same skill. Different stories.

| [EviHire](#evihire) | [EasyReferral](#easyreferral) |
| :---: | :---: |
| ![Code contribution → outreach email](https://github.com/user-attachments/assets/a1a06ba1-8388-496c-949f-f7d3df47c5f8) | ![Paper plane → referral milestones](https://github.com/user-attachments/assets/7fa1d95f-e71a-4058-a659-4248b86ffc2b) |
| Code contribution → outreach email | Paper plane → referral milestones |

## Films

Press play and unmute for the original scores and sound design. [Showcase and 4K masters](https://github.com/BIGBEAR-cjx/product-film-director/releases/tag/showcase-v1)

### EviHire

**English · 71 seconds · UI and character animation** · [Download 4K](https://github.com/BIGBEAR-cjx/product-film-director/releases/download/showcase-v1/EviHire-4K.mp4)

A hiring brief leads to a video interview. Watch **00:34** as a code contribution travels from the candidate’s profile into an email, giving the recruiter a specific reason to reach out.

https://github.com/user-attachments/assets/c9f996e3-a377-4708-8838-79c2a59e1186

### EasyReferral

**Chinese · 69.5 seconds · Illustrated motion** · [Download 4K](https://github.com/BIGBEAR-cjx/product-film-director/releases/download/showcase-v1/EasyReferral-4K.mp4)

“I got the job!” takes us back three weeks to a link in a group chat. At **00:41**, a yellow label carries the candidate’s project experience into the referral email, answering the employer’s opening question.

https://github.com/user-attachments/assets/456c0bca-087b-4c57-b66a-50655829b0f1

*These films informed the design of this skill. They use fictional characters and scenarios. Installing the skill does not download the videos.*

## Frame checks

**One bad frame is enough.** At 30 fps, a missing avatar can disappear and return in 33 milliseconds. Sampling once a second can miss it.

![Missing avatar, controls and experience details on the left. The same frames after repair on the right.](https://github.com/user-attachments/assets/a827b9e8-e33a-4f3b-b303-d942b014a1f3)

*Early cut, before (left) and after (right). Compare each row at the same timestamp.*

| One EasyReferral V2 export at 1080p | Result |
| --- | ---: |
| Independent renders | 2 |
| Frame pairs compared | 2,085 |
| Initial mismatches redrawn | 27 |
| Unresolved mismatches after review | 0 |

A separate 4K export disagreed at just one frame, number 217. A fresh render confirmed the intact image before encoding. These are production examples, not a detection-rate estimate.

**Render twice → Compare PNGs → Redraw → Encode → Decode and check.** Each frame needs two identical valid results. The tools allow four fresh attempts and never substitute a neighboring frame. After encoding, a three-frame check flags changes that immediately reverse. Suspect exports stay in `candidate.mp4` for review.

Both passes can repeat a mistake, and downscaled grayscale checks can miss subtle color changes. Watch the final cut before delivery. [Read the verification guide](references/quality.md)

## How it works

**Understand → Direct → Storyboard → Animate → Refine → Deliver**

![The same highlighted amount travels from a receipt to an expense claim and then to approval.](docs/storyboard.svg)

For an expense app, follow $84.20 from the receipt into the claim and on to approval. For your product, the thread might be a line of code, a booking or a customer request.

## Prompts to try

**Start a launch film**

```text
Use product-film-director to
create a 60–75 second English
launch film for this product.
Pitch three directions. Wait
for my pick, then animate the
hardest 15 seconds first.
```

**Plan from a website**

```text
Use product-film-director to
study https://example.com and
plan a launch film for new
users. Verify the brand and
workflow. List any assets you
still need.
```

**Improve an existing video**

```text
Use product-film-director to
review my cut. Give
timestamped notes on camera
moves, transitions, music and
story. Edit a copy of the
source project, then check
every frame before delivery.
```

## Requirements and FAQ

**Can I render right after installing?** Planning needs an agent that can read the guides and your product materials. Production also needs assets, an editable project and command execution. The optional renderer takes an existing Remotion composition and outputs `film.mp4`, `frames.json` and `qa.json` when checks pass.

**What does it cost?** The skill is free under MIT. Models, media generation and third-party tools may carry separate fees. You can supply your own authorized assets.

**Only have a video?** An agent with video support can review it by timestamp. Precise UI edits and native 4K rendering usually need the source project. The guides are in Simplified Chinese. Request your preferred output language.

## Installation options

[Skills CLI](https://github.com/vercel-labs/skills) behavior varies by client, version and permissions. Other agents can read [SKILL.md](SKILL.md) and its linked guides directly.

<details>
<summary>Manual install and updates</summary>

Choose one new directory. Preserve local changes before updating an existing copy.

```sh
# Codex / Gemini CLI / OpenCode / GitHub Copilot
S="$HOME/.agents/skills/product-film-director"

# Claude Code
# S="$HOME/.claude/skills/product-film-director"

git clone https://github.com/BIGBEAR-cjx/product-film-director.git "$S"
```

For a clean Git clone, update with `git -C "$S" pull --ff-only`

</details>

<details>
<summary>Compatibility and official installation paths</summary>

| Client | Personal skill directory |
| --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | <code>~/.agents/skills/</code> |
| [Claude Code](https://code.claude.com/docs/en/skills) | <code>~/.claude/skills/</code> |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | <code>~/.agents/skills/</code> or <code>~/.gemini/skills/</code> |
| [OpenCode](https://opencode.ai/docs/skills/) | <code>~/.agents/skills/</code> or <code>~/.claude/skills/</code> |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) | <code>~/.agents/skills/</code> or <code>~/.copilot/skills/</code> |

Tested Codex CLI discovery and installation to the Claude Code directory. Other paths follow the linked documentation. Client versions, permissions and cloud environments differ. The Python and Node scripts run independently of the agent.

</details>

<details>
<summary>Run the optional renderer and regression tests</summary>

Use a trusted React project with matching versions of <code>remotion</code>, <code>@remotion/bundler</code> and <code>@remotion/renderer</code>. You also need Python 3.10+, Node.js, Chrome, FFmpeg with libx264 and ffprobe. Tested on macOS with Node 24 and Remotion 4.0.551. Set <code>CHROME</code> to the browser executable if needed.

Set <code>S</code> to the actual skill directory from the film project root. Run from your film project, replacing the entry, composition ID and mix. Choose a new output directory with space for three PNG sequences.

```sh
S="$PWD/.agents/skills/product-film-director"
python3 -m venv "$S/.venv"
PY="$S/.venv/bin/python"
"$PY" -m pip install -r "$S/requirements.txt"
"$PY" "$S/scripts/test_film.py" -v
"$PY" "$S/scripts/film.py" film.jsx Launch render/v1 --audio mix.wav
```

**Omitting `--audio` produces a silent film**, even if the composition has sound. Supply a finished, full-length mix. The renderer expects opaque, constant-frame-rate SDR footage.

To render a 1920 × 1080 composition at 3840 × 2160 with the approved cut's AAC track and identical timeline, run

```sh
"$PY" "$S/scripts/film.py" film.jsx Launch render/v1-4k \
  --scale 2 --audio render/v1/film.mp4 --reference render/v1/film.mp4
```

Successful outputs include `film.mp4`, `frames.json` and `qa.json`. Bring your own product assets, fonts and authorized audio.

</details>

[Directing guide](references/direction.md) · [Motion and sound](references/motion.md) · [MIT License](LICENSE)
