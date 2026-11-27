import os
import shutil

def organize_files():

    directory = os.path.join(os.path.expanduser("~"), "Desktop", "test")

    extensions = {
    # Images
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".bmp": "Images",
    ".webp": "Images",
    ".svg": "Images",
    ".tiff": "Images",
    ".ico": "Images",
    ".heic": "Images",

    # Videos
    ".mp4": "Videos",
    ".avi": "Videos",
    ".mov": "Videos",
    ".mkv": "Videos",
    ".wmv": "Videos",
    ".flv": "Videos",
    ".webm": "Videos",
    ".mpeg": "Videos",
    ".3gp": "Videos",

    # Documents
    ".doc": "Documents",
    ".docx": "Documents",
    ".pdf": "Documents",
    ".txt": "Documents",
    ".rtf": "Documents",
    ".odt": "Documents",
    ".pages": "Documents",

    # Spreadsheets
    ".xls": "Spreadsheets",
    ".xlsx": "Spreadsheets",
    ".csv": "Spreadsheets",
    ".ods": "Spreadsheets",

    # Presentations
    ".ppt": "Presentations",
    ".pptx": "Presentations",
    ".odp": "Presentations",

    # Music and Audio
    ".mp3": "Music",
    ".wav": "Music",
    ".aac": "Music",
    ".flac": "Music",
    ".ogg": "Music",
    ".wma": "Music",
    ".m4a": "Music",

    # Compressed files
    ".zip": "Archives",
    ".rar": "Archives",
    ".7z": "Archives",
    ".tar": "Archives",
    ".gz": "Archives",

    # Programming files
    ".py": "Code",
    ".java": "Code",
    ".cpp": "Code",
    ".c": "Code",
    ".html": "Code",
    ".css": "Code",
    ".js": "Code",
    ".json": "Code",
    ".php": "Code",
    ".sql": "Code"
}

    try:
        for filename in os.listdir(directory):

            file_path = os.path.join(directory, filename)

            if not os.path.isfile(file_path):
                continue

            extension = os.path.splitext(filename)[1].lower()

            if extension in extensions:

                folder_name = extensions[extension]
                folder_path = os.path.join(directory, folder_name)

                os.makedirs(folder_path, exist_ok=True)

                destination_path = os.path.join(folder_path, filename)

                try:
                    if os.path.exists(destination_path):
                        print(f"Skipped {filename}: file already exists.")
                        continue

                    shutil.move(file_path, destination_path)

                    print(f"Moved {filename} to {folder_name}.")

                except (OSError, shutil.Error) as error:
                    print(f"Could not move {filename}: {error}")

            else:
                print(f"Skipped {filename}: unknown extension.")

        print("File organization completed!")

    except FileNotFoundError:
        print("Desktop directory was not found.")

    except PermissionError:
        print("Permission denied when accessing Desktop.")

    except OSError as error:
        print(f"Unexpected error: {error}")


def main():
    print("Welcome to SWYNEX File Organizer!")
    organize_files()


if __name__ == "__main__":
    main()
