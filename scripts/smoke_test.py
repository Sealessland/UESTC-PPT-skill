from __future__ import annotations

from pathlib import Path
import subprocess
import sys

from pptx import Presentation


ROOT = Path(__file__).resolve().parent.parent
GENERATED = ROOT / "assets" / "generated"


def run(cmd: list[str]) -> None:
    completed = subprocess.run(cmd, check=True, cwd=ROOT)
    if completed.returncode != 0:
        raise RuntimeError(f"command failed: {cmd}")


def main() -> int:
    for rel in [
        "SKILL.md",
        "agents/openai.yaml",
        "scripts/generate_assets.py",
        "scripts/generate_template.py",
    ]:
        path = ROOT / rel
        if not path.exists():
            raise FileNotFoundError(path)

    run([sys.executable, str(ROOT / "scripts/generate_assets.py")])
    run([sys.executable, str(ROOT / "scripts/generate_template.py")])

    ppt = GENERATED / "base_template_radio_style_20260524.pptx"
    if not ppt.exists():
        raise FileNotFoundError(ppt)

    prs = Presentation(ppt)
    if len(prs.slides) != 1:
        raise AssertionError(f"expected 1 slide, got {len(prs.slides)}")

    print("smoke_test_ok", ppt, ppt.stat().st_size, len(prs.slides))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
