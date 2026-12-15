"""Generate a compact, reusable AI image prompt formula locking face, style, and light.

Structure of the emitted formula (<= 1000 chars):
- TEMPLATE / NEG / SET: slot-based prompt wrapper, negative guardrails, and seed/weight advice.
- 1) .. 3): three distinct scenes repeating the exact LOCK string verbatim.
- Y/N CHECK: five diagnostic questions to catch likeness, light, palette, and style drift.
"""

from pathlib import Path
import os

# Verbatim lock combining character geometry, film/palette style, and key/fill lighting.
LOCK = (
    "Mina Sato, 27yo Korean, square jaw, hazel eyes, flat brows, "
    "2mm mole under left eye, black chin bob; 35mm Portra 400 f/2.8, "
    "slate/ochre/bone tones, 45deg left soft key, cool fill"
)

SCENES = (
    ("slate coat", "holding umbrella", "rainy tram stop"),
    ("ochre knit", "pouring tea", "quiet cafe"),
    ("bone shirt", "reading notes", "misty pier"),
)

CHECKLIST = (
    "- Jaw, eyes, brows, mole & bob match?",
    "- 45deg left soft key & cool fill?",
    "- Strictly slate/ochre/bone (no neon)?",
    "- 35mm grain & pores (no CGI/plastic)?",
    "- Age 27 & hair untouched by scene?",
)

MAX_CHARS = 1000


def build_formula() -> str:
    """Assemble the complete formula text and enforce length and lock invariants."""
    lines = [
        "TEMPLATE: [LOCK], {outfit}, {action}, {scene}",
        "NEG: CGI, anime, plastic skin, neon, flash",
        "SET: seed 413 | CFG 5.5 | (LOCK:1.2)",
    ]
    for idx, (outfit, action, scene) in enumerate(SCENES, start=1):
        lines.append(f"{idx}) {LOCK}, {outfit}, {action}, {scene}")
    lines.append("Y/N CHECK:")
    lines.extend(CHECKLIST)

    text = "\n".join(lines)
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"Formula length {len(text)} outside 1..{MAX_CHARS} chars")
    if text.count(LOCK) != len(SCENES):
        raise ValueError("Lock string must appear verbatim in every example scene")
    return text


def main() -> None:
    """Write the validated formula to MAKEFUN_OUTPUT_DIR/entry.txt (default /output)."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = build_formula()
    (out_dir / "entry.txt").write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
