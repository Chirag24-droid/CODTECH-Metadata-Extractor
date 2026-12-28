# Image Metadata Extractor with Privacy Analysis

## 1. Introduction

Images contain more information than what we see when we open them. They can also store details such as the date and time a photo was taken, the camera used, and sometimes even the location.

This information is called **metadata**.

I developed this project using Python to extract metadata from images and identify information that could create privacy risks. It helps users understand what personal information their images might reveal before sharing them online.

## 2. Project Objectives

- Extract basic information from images.
- Read EXIF metadata.
- Identify GPS information when available.
- Detect potentially sensitive information.
- Classify privacy risks as LOW, MEDIUM, or HIGH.
- Generate JSON reports.
- Process single images as well as entire folders.

## 3. Technologies Used

- **Python 3:** Main programming language.
- **Pillow:** Used to open images and extract metadata.
- **JSON:** Used to save extracted information and reports.
- **Logging:** Used to record program activities and errors.

## 4. Main Features

1. **Image Information:** Extracts file name, format, dimensions, and color mode.
2. **EXIF Extraction:** Retrieves available information stored inside image files.
3. **GPS Extraction:** Checks whether an image contains location coordinates.
4. **Privacy Analysis:** Checks for GPS, date/time, camera, and software information that could affect privacy.
5. **Risk Classification:** Assigns LOW, MEDIUM, or HIGH based on the number of detected risks.
6. **Batch Processing:** Allows users to process multiple images from a folder.
7. **JSON Reports:** Saves the extracted information and privacy analysis.
8. **Error Handling and Logging:** Handles invalid files and records processing activities.

### Privacy Risk Levels

| Detected Risks | Risk Level |
|---|---|
| 0 | LOW |
| 1–2 | MEDIUM |
| 3 or more | HIGH |

*These are custom thresholds created for this project, not an official security standard.*

## 5. How the Project Works

1. The user runs the Python program.
2. They choose between processing a single image or an entire folder.
3. The program extracts basic image information and available EXIF metadata.
4. It checks for GPS and other potentially sensitive information.
5. It performs privacy analysis and assigns a risk level.
6. The results are displayed and saved in a JSON report.

## 6. Project Structure

```text
04_Metadata_Extractor/
│
├── metadata_extractor.py
├── metadata_extractor_v1.py
├── README.md
├── .gitignore
├── reports/
├── logs/
└── test_images/
```

## 7. Installation and Usage

**Step 1: Clone the repository**

```bash
git clone https://github.com/Chirag24-droid/CODTECH-Metadata-Extractor.git
```

**Step 2: Open the project folder**

```bash
cd CODTECH-Metadata-Extractor
```

**Step 3: Install Pillow**

```bash
python3 -m pip install Pillow
```

**Step 4: Run the program**

```bash
python3 metadata_extractor.py
```

Select an option from the menu and enter the image or folder path when prompted.

## 8. Testing

I tested the project using:

- Images with and without EXIF metadata.
- Images containing date and time information.
- Synthetic metadata containing GPS, camera, and software details.
- Valid and invalid image files.
- Multiple images in a folder.
- Empty folders and incorrect folder paths.
- JSON report generation and logging.

The program successfully handled these test cases.

## 9. Learning Outcomes

Through this project, I learned how to work with image metadata, EXIF information, GPS data, Python libraries, JSON files, and logging.

I also understood how information stored inside images can create privacy concerns and why it is important to be careful when sharing images online.

## 10. Conclusion

This project helped me understand that images can contain personal information that is not directly visible. By developing this tool, I learned how to extract that information and identify possible privacy risks using Python.

It was a useful hands-on experience in Python programming and cybersecurity.

---

**Author:** Chirag Pradip Dubey

**Internship:** CODTECH Cybersecurity Internship

**Disclaimer:** This project is developed for educational purposes. Its privacy risk classification is a basic indicator and does not guarantee that an image is completely safe to share.