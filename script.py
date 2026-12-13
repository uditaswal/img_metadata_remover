#!/usr/bin/env python3
"""
Strip all metadata (including AI generation metadata) from images.
Requires: Pillow (pip install Pillow)
"""

import argparse
import os
from pathlib import Path
from PIL import Image

SUPPORTED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff", ".bmp"}

def strip_metadata(input_path: Path, output_path: Path = None, quality: int = 95) -> bool:
    """Open an image, strip all metadata, and save it."""
    try:
        with Image.open(input_path) as img:
            # Force load the image data
            img.load()

            # Create a clean image with the same pixel data but no metadata
            clean = Image.new(img.mode, img.size)
            clean.putdata(list(img.getdata()))

            # Preserve palette for palette-based images (e.g. some PNGs)
            if img.mode == "P" and img.palette:
                clean.putpalette(img.getpalette())

            # Decide output path
            if output_path is None:
                output_path = input_path.with_stem(input_path.stem + "_cleaned")

            # Save settings
            save_kwargs = {}
            ext = output_path.suffix.lower()

            if ext in {".jpg", ".jpeg"}:
                save_kwargs["quality"] = quality
                save_kwargs["optimize"] = True
                # Explicitly do not pass any exif
            elif ext == ".png":
                save_kwargs["optimize"] = True
            elif ext == ".webp":
                save_kwargs["quality"] = quality
                save_kwargs["method"] = 6

            clean.save(output_path, **save_kwargs)
            print(f"✓ Cleaned: {input_path.name} → {output_path.name}")
            return True

    except Exception as e:
        print(f"✗ Failed: {input_path.name} — {e}")
        return False

def process_path(path: Path, recursive: bool = False, quality: int = 95, inplace: bool = False):
    """Process a single file or a whole directory."""
    if path.is_file():
        if path.suffix.lower() in SUPPORTED_EXTENSIONS:
            out = path if inplace else None
            strip_metadata(path, out, quality)
        else:
            print(f"Skipping unsupported file: {path.name}")
        return

    if path.is_dir():
        pattern = "**/*" if recursive else "*"
        files = [f for f in path.glob(pattern) if f.suffix.lower() in SUPPORTED_EXTENSIONS]

        if not files:
            print("No supported images found.")
            return

        print(f"Found {len(files)} image(s)...\n")
        for f in files:
            out = f if inplace else None
            strip_metadata(f, out, quality)

def main():
    parser = argparse.ArgumentParser(
        description="Remove all metadata (including AI generation metadata) from images."
    )
    parser.add_argument("path", help="Image file or directory")
    parser.add_argument("-r", "--recursive", action="store_true", help="Process directories recursively")
    parser.add_argument("-i", "--inplace", action="store_true", help="Overwrite original files (careful!)")
    parser.add_argument("-q", "--quality", type=int, default=95, help="JPEG/WebP quality (default: 95)")
    args = parser.parse_args()

    path = Path(args.path)
    if not path.exists():
        print(f"Error: {path} does not exist")
        return

    process_path(path, args.recursive, args.quality, args.inplace)

if __name__ == "__main__":
    main()