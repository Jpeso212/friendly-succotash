print("Starting EXIF test...")
from PIL import Image
from PIL.ExifTags import TAGS

# CHANGE THIS TO ONE OF YOUR JPG FILES
image_path = r"D:\PHOTO ARCHIVE\00_Inbox\IMG_1315.JPG"

try:
    image = Image.open(image_path)
    exif = image.getexif()

    if not exif:
        print("No EXIF data found.")
    else:
        date_found = False

        for tag_id, value in exif.items():
            tag = TAGS.get(tag_id, tag_id)

      if tag in ("DateTimeOriginal", "DateTime", "DateTimeDigitized"):
    print(f"{tag}: {value}")
    date_found = True
    break   

        if not date_found:
            print("Date Taken: Not Found")

except Exception as e:
    print(f"Error: {e}")