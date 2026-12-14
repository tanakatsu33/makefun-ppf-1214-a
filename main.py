import os
from pathlib import Path


FORMULA = (
    "FORMULA: Studio photo of [PRODUCT], [SIZE]cm, [MATERIAL+COLOR], "
    "on [SURFACE: matte stone], [BACKGROUND: seamless #F4F1EC], "
    "[LIGHT: 5600K softbox at 10 o'clock + white reflector opposite, soft contact shadow], "
    "[ANGLE: 45-degree three-quarter, camera at mid-height], "
    "[LENS: 85mm, f/8, ISO 100], "
    "[STYLE: premium e-commerce, true color, razor-sharp label, 4:5, no hands/props/text]."
)
EXAMPLE = (
    "EXAMPLE: Studio photo of an amber-glass soy candle, 9cm, matte black lid, "
    "on matte stone, seamless #F4F1EC background, "
    "5600K softbox at 10 o'clock + white reflector opposite, soft contact shadow, "
    "45-degree three-quarter angle, camera at mid-height, 85mm, f/8, ISO 100, "
    "premium e-commerce style, true color, razor-sharp label, 4:5, no hands/props/text."
)
# Keep the two labelled parts on one line, separated by exactly one space.
TEXT = FORMULA + " " + EXAMPLE


def main():
    if not TEXT.strip():
        raise ValueError("Text must not be empty or whitespace-only")
    if "\r" in TEXT or "\n" in TEXT:
        raise ValueError("Text must not contain carriage returns or newlines")
    # Count Unicode characters and whitespace-separated words before encoding.
    if len(TEXT) > 780:
        raise ValueError("Text must not exceed 780 characters")
    if len(TEXT.split()) > 120:
        raise ValueError("Text must not exceed 120 words")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
