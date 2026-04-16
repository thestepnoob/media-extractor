import os
import shutil
from pathlib import Path

# Lists of common image and video formats (all lowercase)
IMAGE_EXTENSIONS = {
    '.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.tif', '.webp', 
    '.heic', '.heif', '.raw', '.cr2', '.nef', '.orf', '.sr2', '.jpx', 
    '.j2k', '.jp2', '.ico', '.svg', '.dng', '.arw', '.nrw', '.rw2'
}

VIDEO_EXTENSIONS = {
    '.mp4', '.mkv', '.avi', '.mov', '.wmv', '.flv', '.webm', '.m4v', 
    '.mpg', '.mpeg', '.m2v', '.mts', '.m2ts', '.ts', '.vob', '.3gp', 
    '.rm', '.rmvb', '.asf', '.divx'
}

MEDIA_EXTENSIONS = IMAGE_EXTENSIONS.union(VIDEO_EXTENSIONS)

def find_and_copy_media(source_dir, dest_dir):
    """
    Recursively finds and copies all media files from source_dir to dest_dir.
    Handles duplicate filenames by appending a counter.
    """
    source_path = Path(source_dir)
    dest_path = Path(dest_dir)

    if not source_path.exists() or not source_path.is_dir():
        print(f"Error: Source directory '{source_dir}' does not exist or is not a folder.")
        return

    # Create destination folder if it doesn't exist
    dest_path.mkdir(parents=True, exist_ok=True)

    copied_count = 0
    error_count = 0

    log_file_path = dest_path / "copy_errors.log"

    print(f"\nScanning for media in: {source_path}")
    print(f"Copying to: {dest_path}\n")

    for root, _, files in os.walk(source_path):
        for file in files:
            file_path = Path(root) / file

            # Check if file extension is in our media list
            if file_path.suffix.lower() in MEDIA_EXTENSIONS:
                try:
                    # To avoid conflicts with files of the same name from different folders,
                    # we generate a new filename if it already exists in the destination.
                    target_file_path = dest_path / file
                    counter = 1

                    while target_file_path.exists():
                        new_name = f"{file_path.stem}_{counter}{file_path.suffix}"
                        target_file_path = dest_path / new_name
                        counter += 1

                    shutil.copy2(file_path, target_file_path)
                    print(f"Copied: {file} -> {target_file_path.name}")
                    copied_count += 1
                except Exception as e:
                    error_msg = f"Error copying {file_path}: {e}"
                    print(error_msg)
                    with open(log_file_path, "a", encoding="utf-8") as f:
                        f.write(error_msg + "\n")
                    error_count += 1

    print("\n--- Summary ---")
    print(f"Files successfully copied: {copied_count}")
    if error_count > 0:
        print(f"Errors: {error_count} (Check 'copy_errors.log' in destination for details)")

if __name__ == "__main__":
    print("=== Media Extractor Utility ===")
    source = input("Please enter the source drive or folder (e.g., D:\\ or E:\\Photos): ").strip()
    destination = input("Please enter the destination folder: ").strip()

    # Remove quotes if path was dragged & dropped
    source = source.strip('"\'')
    destination = destination.strip('"\'')

    if source and destination:
        find_and_copy_media(source, destination)
    else:
        print("Source and destination paths cannot be empty.")

    input("\nPress Enter to exit...")
