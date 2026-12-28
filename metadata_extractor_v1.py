
import os
from PIL import Image, ExifTags


def extract_metadata(image_path):
    """Extract basic properties and EXIF metadata from an image."""

    try:
        with Image.open(image_path) as image:

            print("\n========== IMAGE METADATA ==========")

            # Basic image information
            print("\n--- Basic Information ---")
            print("File Name:", os.path.basename(image_path))
            print("Image Format:", image.format)
            print("Image Dimensions:", image.size)
            print("Image Width:", image.width, "pixels")
            print("Image Height:", image.height, "pixels")
            print("Color Mode:", image.mode)

            # Extract EXIF information
            exif_data = image.getexif()

            print("\n--- EXIF Metadata ---")

            if exif_data:
                for tag_id, value in exif_data.items():
                    tag_name = ExifTags.TAGS.get(tag_id, tag_id)
                    print(f"{tag_name}: {value}")
            else:
                print("No EXIF metadata found.")

            print("\n====================================")

    except FileNotFoundError:
        print("Error: Image file not found.")

    except OSError:
        print("Error: Unable to open this file as an image.")


def main():
    print("=" * 40)
    print("       IMAGE METADATA EXTRACTOR")
    print("=" * 40)

    image_path = input("\nEnter the image file path: ").strip()
    image_path = os.path.expanduser(image_path)

    if not os.path.isfile(image_path):
        print("Error: Invalid file path.")
        return

    extract_metadata(image_path)


if __name__ == "__main__":
    main()
