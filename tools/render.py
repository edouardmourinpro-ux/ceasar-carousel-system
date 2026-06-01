#!/usr/bin/env python3
"""Render HTML carousel slides to PNG via Playwright.

Reads slide-*.html files from --input, outputs slide-*.png to --output.
Default format: 1080x1350 (Instagram carousel 4:5).
"""
import argparse
from pathlib import Path

from playwright.sync_api import sync_playwright


def render_slides(
    input_dir: Path,
    output_dir: Path,
    width: int = 1080,
    height: int = 1350,
    scale: float = 1.0,
) -> list[Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    html_files = sorted(input_dir.glob("slide-*.html"))
    if not html_files:
        raise SystemExit(f"No slide-*.html files found in {input_dir}")

    rendered = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(
            viewport={"width": width, "height": height},
            device_scale_factor=scale,
        )
        page = context.new_page()
        for html_file in html_files:
            output_path = output_dir / f"{html_file.stem}.png"
            page.goto(html_file.as_uri())
            page.wait_for_load_state("networkidle")
            page.screenshot(
                path=str(output_path),
                clip={"x": 0, "y": 0, "width": width, "height": height},
            )
            rendered.append(output_path)
            print(f"✓ {output_path.name}")
        browser.close()
    return rendered


def main():
    parser = argparse.ArgumentParser(
        description="Render carousel HTML slides to PNG via Playwright"
    )
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--width", type=int, default=1080)
    parser.add_argument("--height", type=int, default=1350)
    parser.add_argument(
        "--scale", type=float, default=1.0, help="Device scale factor (2.0 for hi-DPI)"
    )
    args = parser.parse_args()
    render_slides(args.input, args.output, args.width, args.height, args.scale)


if __name__ == "__main__":
    main()
