#!/usr/bin/env python3
"""Create labeled side-by-side Android screenshot comparisons."""

from __future__ import annotations

import argparse
from pathlib import Path

try:
    from PIL import Image, ImageChops, ImageDraw, ImageFont
except ImportError as error:
    raise SystemExit(
        "Pillow is required. Install it in an isolated environment with "
        "`python3 -m pip install 'Pillow>=9'`."
    ) from error


FONT_CANDIDATES = (
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/Library/Fonts/Arial Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
)


def load_font(size: int) -> ImageFont.ImageFont:
    for candidate in FONT_CANDIDATES:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()


def resize_to_height(image: Image.Image, height: int) -> Image.Image:
    width = round(image.width * height / image.height)
    return image.resize((width, height), Image.Resampling.LANCZOS)


def compose(
    left_path: Path,
    right_path: Path,
    output_path: Path,
    left_label: str,
    right_label: str,
    height: int,
    include_diff: bool,
) -> None:
    if height <= 0:
        raise ValueError("height must be greater than zero")
    left = resize_to_height(Image.open(left_path).convert("RGB"), height)
    right = resize_to_height(Image.open(right_path).convert("RGB"), height)
    if left.size != right.size and include_diff:
        raise ValueError("Diff output requires screenshots with the same aspect ratio")

    gap = 32
    label_height = 72
    panels = [left, right]
    labels = [left_label, right_label]
    if include_diff:
        panels.append(ImageChops.difference(left, right))
        labels.append("ABSOLUTE DIFF")

    width = sum(panel.width for panel in panels) + gap * (len(panels) + 1)
    canvas = Image.new("RGB", (width, height + label_height + gap * 2), "#F5F5F5")
    draw = ImageDraw.Draw(canvas)
    font = load_font(36)

    x = gap
    for panel, label in zip(panels, labels):
        draw.text((x, gap // 2), label, fill="#202124", font=font)
        canvas.paste(panel, (x, label_height + gap))
        x += panel.width + gap

    output_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(output_path)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("left", type=Path)
    parser.add_argument("right", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--left-label", default="BASELINE")
    parser.add_argument("--right-label", default="CURRENT")
    parser.add_argument("--height", type=int, default=1500)
    parser.add_argument("--diff", action="store_true")
    arguments = parser.parse_args()

    compose(
        arguments.left,
        arguments.right,
        arguments.output,
        arguments.left_label,
        arguments.right_label,
        arguments.height,
        arguments.diff,
    )
    print(arguments.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
