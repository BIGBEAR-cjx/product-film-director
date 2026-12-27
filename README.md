# Product Film Director

[中文说明](README.zh-CN.md) · [MIT License](LICENSE)

A Codex skill for planning and producing software launch films. Follow one user through one task, design a signature transition, and check every rendered frame before delivery.

The directing guides and skill instructions are in Simplified Chinese. You can request the script, storyboard, or film in your preferred language. The optional command-line tools use English and work independently of Codex.

## Install

Clone into a new skill directory. If you already have a local copy, preserve any edits before updating.

```sh
S="${CODEX_HOME:-$HOME/.codex}/skills/product-film-director"
git clone https://github.com/BIGBEAR-cjx/product-film-director.git "$S"
```

Open your product project in a new Codex session and try this prompt.

> Use $product-film-director to plan a 60-second English launch film for this product. Verify the actual workflow, propose three creative directions, and stop before rendering.

Or, with an existing composition, ask for a checked export.

> Use $product-film-director to export the approved 1080p composition in 4K. Keep the timing and audio. Compare two independent renders and inspect the decoded MP4 before delivery.

## What the render checks catch

A single missing avatar can last just 33 milliseconds at 30 fps. A one-frame-per-second review can miss it.

1. Two separate browser runs render numbered lossless PNGs.
2. Missing, damaged, transparent or differing frames get up to four independent redraws. Encoding requires two matching valid results at every frame number.
3. The tool decodes the MP4, compares it with the checked frames and flags abrupt changes that reverse one frame later. A flagged export stays in `candidate.mp4` for review.

Both passes can reproduce the same mistake. The decoded comparison uses downscaled grayscale frames, so subtle color changes or small defects can escape detection. Review flagged frames, transitions and playback manually.

## Optional render tools

For a trusted React/Remotion project with matching versions of `remotion`, `@remotion/bundler` and `@remotion/renderer`. Use Python 3.10+, Node.js, Chrome, FFmpeg with libx264, and ffprobe. Tested on macOS with Node 24 and Remotion 4.0.551. Set `CHROME` to the browser executable if needed. No product footage, music, fonts or third-party licenses are bundled.

```sh
S="${CODEX_HOME:-$HOME/.codex}/skills/product-film-director"
python3 -m venv "$S/.venv"
"$S/.venv/bin/python" -m pip install -r "$S/requirements.txt"
"$S/.venv/bin/python" "$S/scripts/test_film.py" -v
```

Run from your film project. Substitute the actual entry point, composition ID and finished audio mix. Use a fresh output directory with room for three PNG sequences.

```sh
"$S/.venv/bin/python" "$S/scripts/film.py" film.jsx Launch render/v1 --audio mix.wav
```

The renderer expects opaque, constant-frame-rate SDR footage. **Omitting `--audio` produces a silent film**, even if the composition contains audio. Use `--scale 2` for a 1920 × 1080 composition targeting 3840 × 2160. Pass `--reference approved.mp4` only for an identical timeline. Successful exports include `film.mp4`, `frames.json` and `qa.json`.

## Guides

[Skill workflow](SKILL.md) · [Story and direction](references/direction.md) · [Motion and sound](references/motion.md) · [Flicker checks](references/quality.md)
