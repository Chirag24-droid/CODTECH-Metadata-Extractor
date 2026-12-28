
import os
import json
import logging
from datetime import datetime
from PIL import Image, ExifTags, UnidentifiedImageError 

REPORTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "reports")
os.makedirs(REPORTS_DIR, exist_ok=True)

LOGS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs")
os.makedirs(LOGS_DIR, exist_ok=True)

LOG_FILE = os.path.join(LOGS_DIR, "metadata_extractor.log")

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

SUPPORTED_FORMATS = (
    ".jpg",
    ".jpeg",
    ".png",
    ".tiff",
    ".tif",
    ".bmp",
    ".gif",
    ".webp"
)

def convert_gps_coordinates(gps_data):
    """Convert GPS coordinates from degrees, minutes and seconds to decimal."""

    def convert_to_degrees(value):
        degrees = float(value[0])
        minutes = float(value[1])
        seconds = float(value[2])

        return degrees + (minutes / 60) + (seconds / 3600)

    try:
        latitude = convert_to_degrees(gps_data[2])
        longitude = convert_to_degrees(gps_data[4])

        if gps_data[1] == "S":
            latitude = -latitude

        if gps_data[3] == "W":
            longitude = -longitude

        return {
            "latitude": latitude,
            "longitude": longitude
        }

    except (KeyError, IndexError, TypeError, ValueError):
        return None

def save_report(metadata):
    """Save extracted metadata into a timestamped JSON report."""

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

    report_name = f"metadata_report_{timestamp}.json"
    report_path = os.path.join(REPORTS_DIR, report_name)

    with open(report_path, "w", encoding="utf-8") as report_file:
        json.dump(metadata, report_file, indent=4, ensure_ascii=False)

    logging.info("JSON report saved successfully: %s", report_path)

    print("\n[+] JSON report saved successfully!")
    print("Report location:", report_path)
    

def analyze_privacy(metadata):
    """Identify potentially sensitive information in image metadata."""

    risks = []

    # Check for GPS information
    if metadata.get("gps"):
        risks.append(
            "GPS coordinates found. Someone may identify where the photo was taken."
        )

    # Check for date and time information
    exif_data = metadata.get("exif", {})

    if "DateTime" in exif_data:
        risks.append(
            "Date and time information found. It may reveal when the photo was taken."
        )

    # Check for camera information
    if "Make" in exif_data or "Model" in exif_data:
        risks.append(
            "Camera information found. It may reveal the device used to capture the photo."
        )

    # Check for editing software
    if "Software" in exif_data:
        risks.append(
            "Software information found. It may reveal which application processed the image."
        )

    risk_count = len(risks)

    if risk_count == 0:
        risk_level = "LOW"
    elif risk_count <= 2:
        risk_level = "MEDIUM"
    else:
        risk_level = "HIGH"

    print("\n========== PRIVACY ANALYSIS ==========")

    if risks:
        for risk in risks:
            print("[WARNING]", risk)
    else:
        print("[+] No checked privacy-sensitive metadata found.")

    print("Total potential privacy risks:", risk_count)
    print("Privacy Risk Level:", risk_level)

    metadata["privacy_analysis"] = {
        "potential_risks": risks,
        "risk_count": risk_count,
        "risk_level": risk_level
    }

    return metadata


def extract_metadata(image_path):
    """Extract image properties, EXIF and GPS metadata."""

    metadata = {}

    logging.info("Processing image: %s", image_path)

    try:
        with Image.open(image_path) as image:

            print("\n========== IMAGE METADATA ==========")

            # Basic image information
            metadata["file_name"] = os.path.basename(image_path)
            metadata["format"] = image.format
            metadata["width"] = image.width
            metadata["height"] = image.height
            metadata["color_mode"] = image.mode

            print("\n--- Basic Information ---")
            print("File Name:", metadata["file_name"])
            print("Image Format:", metadata["format"])
            print("Image Width:", image.width, "pixels")
            print("Image Height:", image.height, "pixels")
            print("Color Mode:", image.mode)

            # Extract EXIF information
            exif_data = image.getexif()
            exif_metadata = {}

            print("\n--- EXIF Metadata ---")

            if exif_data:
                for tag_id, value in exif_data.items():

                    tag_name = ExifTags.TAGS.get(tag_id, str(tag_id))

                    if tag_name == "DateTime":
                        try:
                            value = datetime.strptime(
                                str(value), "%Y:%m:%d %H:%M:%S"
                            ).strftime("%d-%m-%Y %H:%M:%S")
                        except ValueError:
                            pass

                    exif_metadata[tag_name] = str(value)
                    print(f"{tag_name}: {value}")

            else:
                print("No EXIF metadata found.")

            metadata["exif"] = exif_metadata

            # GPS extraction
            print("\n--- GPS Information ---")

            gps_info = None

            if exif_data:
                gps_ifd = exif_data.get_ifd(ExifTags.IFD.GPSInfo)

                if gps_ifd:
                    gps_data = {
                        ExifTags.GPSTAGS.get(tag_id, tag_id): value
                        for tag_id, value in gps_ifd.items()
                    }

                    gps_info = convert_gps_coordinates(gps_data)

            if gps_info:
                metadata["gps"] = gps_info
                print("Latitude:", gps_info["latitude"])
                print("Longitude:", gps_info["longitude"])
            else:
                metadata["gps"] = None
                print("No GPS information available.")

            print("\n====================================")

            metadata = analyze_privacy(metadata)

            logging.info("Metadata extracted successfully: %s", image_path)

            return metadata

    except FileNotFoundError:
        logging.error("Image file not found: %s", image_path)
        print("Error: Image file not found.")

    except PermissionError:
        logging.error("Permission denied: %s", image_path)
        print("Error: Permission denied. Cannot access this image.")

    except UnidentifiedImageError:
        logging.error("Invalid or unsupported image: %s", image_path)
        print("Error: Invalid or unsupported image file.")

    except OSError:
        logging.exception("Unable to read image: %s", image_path)
        print("Error: Unable to read the image file.")

    return None

def process_folder(folder_path):
    """Extract metadata from all supported images in a folder."""

    image_files = []

    for file_name in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file_name)

        if os.path.isfile(file_path):
            if file_name.lower().endswith(SUPPORTED_FORMATS):
                image_files.append(file_path)

    if not image_files:
        print("\nNo supported images found in this folder.")
        return

    print(f"\nFound {len(image_files)} supported image(s).")

    successful = 0
    failed = 0

    for image_path in image_files:
        print("\nProcessing:", os.path.basename(image_path))

        metadata = extract_metadata(image_path)

        if metadata:
            save_report(metadata)
            successful += 1
        else:
            failed += 1

    print("\n========== BATCH PROCESSING SUMMARY ==========")
    print("Total images found:", len(image_files))
    print("Successfully processed:", successful)
    print("Failed:", failed)
    print("==============================================")

def main():
    print("=" * 45)
    print("          IMAGE METADATA EXTRACTOR")
    print("=" * 45)

    print("\n1. Extract metadata from a single image")
    print("2. Extract metadata from an entire folder")

    choice = input("\nEnter your choice (1 or 2): ").strip()

    if choice == "1":
        image_path = input("\nEnter the image file path: ").strip()
        image_path = os.path.expanduser(image_path)

        if not os.path.isfile(image_path):
            print("Error: Invalid file path.")
            return

        metadata = extract_metadata(image_path)

        if metadata:
            save_report(metadata)

    elif choice == "2":
        folder_path = input("\nEnter the folder path: ").strip()
        folder_path = os.path.expanduser(folder_path)

        if not os.path.isdir(folder_path):
            print("Error: Invalid folder path.")
            return

        process_folder(folder_path)

    else:
        print("Invalid choice. Please select 1 or 2.")


if __name__ == "__main__":
    main()