import os
import re


def delete_ds_store(folder_path):
    """Recursively delete all .DS_Store and .DS_Store.plist files in the given folder and all its subfolders."""
    ds_store_pattern = re.compile(r"^\.DS_Store(\.plist)?$")
    deleted_count = 0

    for root, _, files in os.walk(folder_path, topdown=False):
        for file in files:
            if ds_store_pattern.match(file):
                file_path = os.path.join(root, file)
                try:
                    os.remove(file_path)
                    print(f"Deleted: {file_path}")
                    deleted_count += 1
                except Exception as e:
                    print(f"Error deleting {file_path}: {e}")
    return deleted_count


def main():
    folder_path = input("Enter the path of the folder: ").strip()

    if not os.path.exists(folder_path):
        print(f"Error: Folder {folder_path} does not exist.")
        return

    deleted_count = delete_ds_store(folder_path)
    print(
        f"\nAll .DS_Store files and .DS_Store.plist files have been deleted from {folder_path} and all its subfolders!"
    )
    print(f"Total files deleted: {deleted_count}")


if __name__ == "__main__":
    main()
