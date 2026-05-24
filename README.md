# UESTC-PPT-skill

Reusable UESTC-style PowerPoint template skill for Codex and local scripting.

This repository packages a PPT visual system derived from the local reference deck:

- `/home/sealessland/Downloads/最新无线电汇报.pptx`

The repo is designed to remain usable after publishing:

- the extracted template assets are tracked in `assets/generated/`
- `generate_template.py` can build the base template without the original reference PPT
- `generate_assets.py` refreshes assets only when the local reference PPT is available

## Repository layout

- `SKILL.md`
  Skill instructions and invocation guidance.
- `agents/openai.yaml`
  UI metadata for Codex skill surfaces.
- `scripts/generate_assets.py`
  Refresh template assets from the local reference PPT when available.
- `scripts/generate_template.py`
  Generate the reusable base PPT template.
- `scripts/smoke_test.py`
  End-to-end repository validation.
- `assets/generated/`
  Extracted and derived template assets, plus the generated base template.

## Quick start

Create a virtual environment and install dependencies:

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
```

Generate the base template:

```bash
.venv/bin/python scripts/generate_template.py
```

Run the smoke test:

```bash
.venv/bin/python scripts/smoke_test.py
```

## Output

Main reusable artifact:

- `assets/generated/base_template_radio_style_20260524.pptx`

## Refreshing from the local reference PPT

If the original local reference deck exists at:

- `/home/sealessland/Downloads/最新无线电汇报.pptx`

you can refresh extracted assets with:

```bash
.venv/bin/python scripts/generate_assets.py
```

If that file does not exist, the repository still works using the tracked assets already committed under `assets/generated/`.

## Installing as a local Codex skill

Copy or sync this repository into:

- `~/.codex/skills/uestc-ppt`

The local installed copy should contain:

- `SKILL.md`
- `agents/openai.yaml`
- `scripts/`
- `assets/generated/`

## Validation goal

The repository is considered healthy when:

1. `scripts/generate_template.py` runs successfully
2. `scripts/smoke_test.py` passes
3. `assets/generated/base_template_radio_style_20260524.pptx` is produced
