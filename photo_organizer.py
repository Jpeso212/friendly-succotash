# ============================================
# Photo Organizer Professional
# Version 1.6
# Created by Jose Taveras
# ============================================

import os
from pathlib import Path
from datetime import datetime

from PIL import Image
from PIL.ExifTags import TAGS

print("=" * 50)
print("      PHOTO ORGANIZER PROFESSIONAL")
print("               Version 1.6")
print("=" * 50)
print()
def get_best_photo_date(file_path):
    try:
        image = Image.open(file_path)
        exif = image.getexif()

        if exif:
            tags = {}

            for tag_id, value in exif.items():
                tags[TAGS.get(tag_id, tag_id)] = value

            for key in ("DateTimeOriginal", "DateTime", "DateTimeDigitized"):
                if key in tags:
                    return str(tags[key]), key

    except Exception:
        pass

    modified = datetime.fromtimestamp(
        Path(file_path).stat().st_mtime
    ).strftime("%Y-%m-%d %H:%M:%S")

    return modified, "File Modified"
archive_path = input("Enter the location of your Photo Archive: ")
print()

if not os.path.exists(archive_path):
    print("❌ Photo Archive not found.")
    quit()

print("✅ Photo Archive found!")

inbox_path = os.path.join(archive_path, "00_Inbox")

if not os.path.exists(inbox_path):
    print("❌ Inbox folder not found.")
    quit()

print("✅ Inbox found!")
print()
print("=" * 50)
print("SCANNING INBOX")
print("=" * 50)

files = sorted(os.listdir(inbox_path))

photo_extensions = {
    ".jpg": 0,
    ".jpeg": 0,
    ".png": 0,
    ".heic": 0,
    ".webp": 0
}

video_extensions = {
    ".mov": 0,
    ".mp4": 0,
    ".avi": 0,
    ".mkv": 0
}

photo_count = 0
video_count = 0
for index, file in enumerate(files, start=1):

    extension = os.path.splitext(file)[1].lower()

    print(f"[{index}/{len(files)}] {file}")

    if extension in photo_extensions:
        photo_extensions[extension] += 1
        photo_count += 1

        print("       ✓ Photo")

        full_path = os.path.join(inbox_path, file)
        best_date, date_source = get_best_photo_date(full_path)

        print(f"       ✓ Best Date : {best_date}")
        print(f"       ✓ Source    : {date_source}")

    elif extension in video_extensions:
        video_extensions[extension] += 1
        video_count += 1

        print("       ✓ Video")

    else:
        print("       ? Unknown")

    print()
    print("=" * 50)
print("SUMMARY")
print("=" * 50)

print(f"Total Files : {len(files)}")
print(f"Photos      : {photo_count}")
print(f"Videos      : {video_count}")

print()
print("PHOTO TYPES")
print("-" * 50)

for ext, count in photo_extensions.items():
    if count > 0:
        print(f"{ext.upper():<8} {count}")

print()
print("VIDEO TYPES")
print("-" * 50)

for ext, count in video_extensions.items():
    if count > 0:
        print(f"{ext.upper():<8} {count}")

print()
print("=" * 50)
print("Ready to organize your archive.")
print("=" * 50)