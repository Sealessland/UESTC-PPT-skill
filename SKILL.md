---
name: uestc-ppt
description: Create or restyle PowerPoint decks using the UESTC radio-report visual template. Use when the task is to build a course-report PPT, extract reusable template assets from the local reference PPT, generate a reusable base template, or restyle an existing deck into the same UESTC look without changing the core content.
---

# UESTC PPT

Use this skill when the user wants a PPT in the style of the local UESTC reference deck:

- `/home/sealessland/Downloads/最新无线电汇报.pptx`

## What this skill provides

- A reusable UESTC-style base PPT template
- Extracted local template assets
- Deterministic Python scripts for generating the base template and concrete decks

## Workflow

1. Refresh template assets from the local reference deck:

```bash
python scripts/generate_assets.py
```

2. Install runtime dependencies in your active Python environment:

```bash
python -m pip install -r requirements.txt
```

3. Generate the reusable base template:

```bash
python scripts/generate_template.py
```

4. Run the smoke test:

```bash
python scripts/smoke_test.py
```

5. If the task is to create or restyle a concrete report deck, use the example under:

- `references/course_report_ppt/`

That folder explains how this template was used in the local StreamVLN course-report workflow, but the skill itself is self-contained and does not require that external project.

## Style rules

- Prefer direct reuse of extracted template assets over hand-drawn approximations.
- Keep the UESTC header, watermark, footer motto, and cover composition consistent.
- When fixing visual defects, first check whether the problem is due to wrong crop, wrong aspect ratio, or wrong asset choice before changing layout values.
- For cover images, avoid stretching source photos. Prefer template-consistent crops.
- For footer, use the motto graphic plus the two blue line accents.

## Files

- `scripts/generate_assets.py`
- `scripts/generate_template.py`
- `scripts/smoke_test.py`
- `requirements.txt`
- `assets/generated/`
- `references/course_report_ppt/`

## Outputs

Primary reusable output:

- `assets/generated/base_template_radio_style_20260524.pptx`

Working example output:

- generated from this repo by adapting the base template for a concrete report
