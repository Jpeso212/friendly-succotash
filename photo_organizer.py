# ============================================
# Photo Organizer v1.2
# Created by Jose Taveras
# ============================================

import os

print("======================================")
print("      PHOTO ORGANIZER v1.2")
print("======================================")
print()

archive_path = input("Enter the location of your Photo Archive: ")

print()

if os.path.exists(archive_path):
    print("✅ Photo Archive found!")

    inbox_path = os.path.join(archive_path, "00_Inbox")

    if os.path.exists(inbox_path):
        print("✅ Inbox found!")

        files = os.listdir(inbox_path)

        photo_extensions = (
            ".jpg", ".jpeg", ".png", ".gif",
            ".bmp", ".tif", ".tiff", ".heic",
            ".webp"
        )

        video_extensions = (
            ".mp4", ".mov", ".avi",
            ".mkv", ".wmv", ".m4v"
        )

        photo_count = 0
        video_count = 0

        for file in files:
            extension = os.path.splitext(file)[1].lower()

            if extension in photo_extensions:
                photo_count += 1
            elif extension in video_extensions:
                video_count += 1

        print()
        print(f"Total files : {len(files)}")
        print(f"Photos      : {photo_count}")
        print(f"Videos      : {video_count}")

    else:
        print("❌ Inbox not found.")

else:
    print("❌ Photo Archive not found.")