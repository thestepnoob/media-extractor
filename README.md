# Media Extractor Utility

A robust and efficient Python utility designed to recursively scan directories and recover media files (images and videos). This tool is particularly useful for extracting media from complex folder structures, backup drives, or disorganized storage.

## 🚀 Features

- **Recursive Discovery**: Deep scans all subdirectories to find every media file.
- **Smart Filtering**: Automatically identifies files based on a comprehensive list of common image and video extensions.
- **Collision Management**: Detects files with the same name originating from different directories and renames them numerically to prevent data loss.
- **Logging**: Generates detailed error logs (`copy_errors.log`) if specific files cannot be read or copied due to permission or corruption issues.
- **Interactive Interface**: Simple command-line interface with drag-and-drop path support.

## 🛠 Tech Stack

- **Language**: Python 3.x
- **Libraries**: Pathlib, OS, Shutil (Standard Library - No external dependencies required!)

## 📋 Installation

1. Ensure you have Python installed.
2. Clone this folder to your local machine.

## 📖 Usage

1. Run the script:
   ```bash
   python media_extractor.py
   ```
2. **Source Path**: Enter the path of the folder you want to scan (e.g., `D:\Old_Backups`).
3. **Destination Path**: Enter the path where you want all media to be gathered (e.g., `C:\Extracted_Media`).
4. The tool will summarize the scan and list any issues encountered.

## 🎥 Supported Extensions

- **Images**: .jpg, .jpeg, .png, .gif, .bmp, .webp, .tiff
- **Videos**: .mp4, .mkv, .mov, .avi, .wmv, .flv, .webm

## 📜 License

MIT License.
