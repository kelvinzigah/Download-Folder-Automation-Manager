#!/usr/bin/env python3

import os
import shutil
from pathlib import Path

IGNORE_EXTENSIONS = [".crdownload", ".part", ".tmp"]

# Define file categories and their extensions
EXTENSION_MAP = {
    # Documents
    '.pdf': 'Documents',
    '.doc': 'Documents',
    '.docx': 'Documents',
    '.txt': 'Documents',
    '.odt': 'Documents',
	'.epub': 'Documents',

    # Images
    '.png': 'Images',
    '.jpg': 'Images',
    '.jpeg': 'Images',
    '.gif': 'Images',
    '.svg': 'Images',
    '.ico': 'Images',

    # Videos
    '.mp4': 'Videos',
    '.mkv': 'Videos',
    '.avi': 'Videos',
    '.mov': 'Videos',

    # Audio
    '.mp3': 'Audio',
    '.wav': 'Audio',
    '.aac': 'Audio',

    # Archives
    '.zip': 'Archives',
    '.tar': 'Archives',
    '.gz': 'Archives',
    '.rar': 'Archives',

    # Applications
    '.exe': 'Applications',
    '.deb': 'Applications',
    '.appimage': 'Applications',
}

def organize_downloads():
    # Define the path to the Downloads folder
    downloads_path = Path.home() / 'Downloads'

    if not downloads_path.exists():
        print(f"Downloads folder not found at: {downloads_path}")
        return

    print(f"Organizing files in: {downloads_path}")

    # Iterate over all items in the Downloads folder
    for file_path in downloads_path.iterdir():
        
        # Skip incomplete download temp files
        if any(file_path.name.endswith(ext) for ext in IGNORE_EXTENSIONS):
        	continue
            
        #Skip destination folders to avoid infinite loops
        if file_path.name in EXTENSION_MAP.values() or file_path.name == "SubFolders" or file_path.name == "Others":
            continue
        
        # Get file extension and determine destination folder name
        if file_path.is_dir():
            destination_folder_name = "SubFolders"
        
        else:
            extension = file_path.suffix.lower()
            destination_folder_name = EXTENSION_MAP.get(extension, "Others")  # Default to 'Others'

        destination_folder = downloads_path / destination_folder_name

        # Create the destination folder if it doesn't exist
        if not destination_folder.exists():
            destination_folder.mkdir(parents=True, exist_ok=True)

        # Define the final destination path for the file
        destination_file_path = destination_folder / file_path.name

        # Move the file
        try:
            shutil.move(str(file_path), str(destination_file_path))
            print(f"Moved: {file_path.name} -> {destination_folder_name}")
        except shutil.Error as e:
            print(f"Error moving file {file_path.name}: {e}")

if __name__ == "__main__":
    organize_downloads()
