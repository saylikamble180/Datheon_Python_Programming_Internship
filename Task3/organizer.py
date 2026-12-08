"""
Automated File Organiser & CLeanup  Utilty

A Python utility that scans a directory, identifies file based on their extensions, 
and organise them into category-specific floders.
"""

import os
import shutil
import logging
from pathlib import Path


# Configure logging
log_file = Path(__file__).parent / "organizer.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(log_file, encoding="utf-8"),
        logging.StreamHandler()
    ]
)


# Directory to organize
SOURCE_DIR = Path(__file__).parent / "test_files"


# Extension mapping dictionary
file_categories = {
    ".pdf": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",

    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",

    ".mp4": "Videos",
    ".mkv": "Videos",

    ".mp3": "Audio",
    ".wav": "Audio",

    ".py": "Code",
    ".java": "Code",

    ".zip": "Archives"
}


def get_file_category(filename):
    """Return the category of a file based on its extension."""

    ext = Path(filename).suffix.lower()
    category = file_categories.get(ext, "others")

    return category


def scan_directory():
    """Scan the source directory and return a list of files."""

    file_list = []

    try:
        with os.scandir(SOURCE_DIR) as files:
            for file in files:
                if file.is_file():
                    file_list.append(file.name)

    except FileNotFoundError:
        logging.warning("Source directory not found.")

    except PermissionError:
        logging.error("Permission denied while scanning directory.")

    except OSError as e:
        logging.error(f"File system error: {e}")

    return file_list


def identify_extensions(file_list):
    """Display the extensions of the given files."""

    for filename in file_list:
        ext = Path(filename).suffix.lower()
        print(filename, "->", ext)


def file_category(file_list):
    """Display each filename and its category."""

    for filename in file_list:
        category = get_file_category(filename)
        print(filename, "->", category)


def get_unique_path(destination_path):
    """Generate a unique filename if a naming collision occurs."""

    if not destination_path.exists():
        return destination_path

    folder = destination_path.parent
    stem = destination_path.stem
    suffix = destination_path.suffix

    counter = 1

    while True:
        new_filename = f"{stem}_{counter}{suffix}"
        new_path = folder / new_filename

        if not new_path.exists():
            return new_path

        counter += 1


def organize_file(file_list):
    """Move files into category folders and display execution summary."""

    total_files = len(file_list)
    relocated = 0
    failed = 0

    for filename in file_list:

        category = get_file_category(filename)

        destination_folder = SOURCE_DIR / category
        source_path = SOURCE_DIR / filename

        try:
            # Create the category folder if it does not exist.
            os.makedirs(destination_folder, exist_ok=True)

            destination_path = destination_folder / filename

            # Handle naming collisions by generating a unique filename.
            destination_path = get_unique_path(destination_path)

            shutil.move(source_path, destination_path)

            relocated += 1

            logging.info(
                f"Moved {filename} to {destination_folder.name}"
            )

        except PermissionError:
            failed += 1

            logging.error(
                f"Permission denied. Unable to move {filename}."
            )

        except OSError as e:
            failed += 1

            logging.error(
                f"File system error while moving {filename}: {e}"
            )

    # Execution summary
    print("\n===== Organization Summary =====")
    print(f"Total files found      : {total_files}")
    print(f"Files relocated        : {relocated}")
    print(f"Files failed           : {failed}")
    print("================================")

    logging.info(
        f"Organization completed. "
        f"Total: {total_files}, "
        f"Relocated: {relocated}, "
        f"Failed: {failed}"
    )


def main():
    """Display the menu and handle user choices."""

    while True:

        print("\n==== File Organiser ====")
        print("1. View Files")
        print("2. View File Extensions")
        print("3. View File Category")
        print("4. Organise Files")
        print("5. Exit")

        try:
            choice = int(input("Enter choice: "))

        except ValueError:
            print("Enter a valid input.")
            continue

        except KeyboardInterrupt:
            print("\nProgram interrupted by user.")
            break

        files = scan_directory()

        if choice == 1:

            if not files:
                print("No files found in the current folder.")
            else:
                print("\nFiles in directory:")
                for filename in files:
                    print(filename)

        elif choice == 2:

            if not files:
                print("No files found in the current folder.")
            else:
                identify_extensions(files)

        elif choice == 3:

            if not files:
                print("No files found in the current folder.")
            else:
                file_category(files)

        elif choice == 4:

            if not files:
                print("No files found in the current folder.")
            else:
                organize_file(files)

        elif choice == 5:

            print("Thank you!")
            logging.info("Program exited.")
            break

        else:
            print("Invalid choice. Please select between 1 and 5.")


if __name__ == "__main__":
    main()