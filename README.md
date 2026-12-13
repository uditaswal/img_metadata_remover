# Strip Image Metadata

A simple Python tool that removes all metadata (including AI generation metadata) from images.

AI image generators (Midjourney, DALL·E, Stable Diffusion, Flux, Leonardo, etc.) often embed metadata such as:

- Generation prompts
- Model name and version
- Seed values
- Software information
- XMP / EXIF / IPTC data

This tool strips **all** of that metadata while preserving the image quality.

---

## Features

- Removes EXIF, XMP, IPTC, and PNG text chunks
- Works with JPEG, PNG, WebP, TIFF, and BMP
- Batch processing (single file or entire folders)
- Recursive directory support
- Option to overwrite original files or create cleaned copies
- Adjustable quality for JPEG/WebP

---

## Requirements

- Python 3.7+
- [Pillow](https://python-pillow.org/)

Install Pillow:

```bash
pip install Pillow

```

---

## Usage

### Basic usage

Clean a single image (creates `photo_cleaned.jpg`):

```bash
python script.py photo.jpg

```

Clean an entire folder:

```bash
python script.py ./my_images/

```

Recursive (include subfolders):

```bash
python script.py ./my_images/ -r

```

Overwrite original files:

```bash
python script.py photo.jpg --inplace

```

> **Warning:** `--inplace` permanently overwrites the original file. Use with caution.

Adjust quality (JPEG / WebP):

```bash
python script.py photo.jpg -q 90

```

---

## Command-line Options

| Option | Description | Default |
| --- | --- | --- |
| `path` | Image file or directory to process | Required |
| `-r`, `--recursive` | Process directories recursively | Off |
| `-i`, `--inplace` | Overwrite original files instead of creating new ones | Off |
| `-q`, `--quality` | JPEG/WebP quality (1–100) | `95` |

---

## Examples

```bash
# Clean one image
python script.py cat.png

# Clean all images in a folder
python script.py ./generated/

# Clean everything recursively and overwrite
python script.py ./ai_art/ -r --inplace

# Lower quality to reduce file size
python script.py landscape.jpg -q 85

```

---

## Notes

* By default, the script creates a new file with `_cleaned` added to the filename so the original is preserved.
* The tool creates a completely new image object and copies only the pixel data — no metadata is carried over.
* This method is effective against metadata embedded by most major AI image generators.
* For maximum thoroughness on complex files, some users also use `exiftool -all=`, but this script is sufficient for the vast majority of cases.

