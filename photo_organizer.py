# ============================================
# Photo Organizer Professional
# Version 1.7
# Created by Jose Taveras
# ============================================

import os
from pathlib import Path
from datetime import datetime
from PIL import Image
from PIL.ExifTags import TAGS

print("="*50)
print("      PHOTO ORGANIZER PROFESSIONAL")
print("               Version 1.7")
print("="*50)
print()

def get_best_photo_date(file_path):
    try:
        image=Image.open(file_path)
        exif=image.getexif()
        if exif:
            tags={TAGS.get(k,k):v for k,v in exif.items()}
            for key in ("DateTimeOriginal","DateTime","DateTimeDigitized"):
                if key in tags:
                    return str(tags[key]),key
    except Exception:
        pass
    return datetime.fromtimestamp(Path(file_path).stat().st_mtime).strftime("%Y-%m-%d %H:%M:%S"),"File Modified"

archive_path=input("Enter the location of your Photo Archive: ")
print()
if not os.path.exists(archive_path):
    print("❌ Photo Archive not found."); raise SystemExit
print("✅ Photo Archive found!")

inbox_path=os.path.join(archive_path,"00_Inbox")
if not os.path.exists(inbox_path):
    print("❌ Inbox folder not found."); raise SystemExit
print("✅ Inbox found!\n")
print("="*50); print("SCANNING INBOX"); print("="*50)

files=sorted(os.listdir(inbox_path))
photo_ext={".jpg":0,".jpeg":0,".png":0,".heic":0,".webp":0}
video_ext={".mov":0,".mp4":0,".avi":0,".mkv":0}
pc=vc=0

for i,file in enumerate(files,1):
    ext=os.path.splitext(file)[1].lower()
    print(f"[{i}/{len(files)}] {file}")
    if ext in photo_ext:
        photo_ext[ext]+=1; pc+=1
        print("       ✓ Photo")
        best,src=get_best_photo_date(os.path.join(inbox_path,file))
        print(f"       ✓ Best Date : {best}")
        print(f"       ✓ Source    : {src}")
        dest=os.path.join("Photos",best[:4],best[5:7])
        print(f"       ✓ Destination : {dest}")
    elif ext in video_ext:
        video_ext[ext]+=1; vc+=1
        print("       ✓ Video")
    else:
        print("       ? Unknown")
    print()

print("="*50); print("SUMMARY"); print("="*50)
print(f"Total Files : {len(files)}")
print(f"Photos      : {pc}")
print(f"Videos      : {vc}")
