import os


def remove_prefix_from_items(directory, prefix):
    """
    Removes the specified prefix from file and folder names in the given directory
        and all its subdirectories.
    """
    for root, dirs, files in os.walk(directory, topdown=False):
        # topdown=False ensures that files/folders inside are renamed first,
        # then the folder itself, to avoid path issues.

        for name in files:
            if name.startswith(prefix):
                old_path = os.path.join(root, name)
                new_name = name[len(prefix) :]
                new_path = os.path.join(root, new_name)
                try:
                    os.rename(old_path, new_path)
                    print(f"Renamed file: {old_path} -> {new_path}")
                except OSError as e:
                    print(f"Error renaming file {old_path}: {e}")

        for name in dirs:
            if name.startswith(prefix):
                old_path = os.path.join(root, name)
                new_name = name[len(prefix) :]
                new_path = os.path.join(root, new_name)
                try:
                    os.rename(old_path, new_path)
                    print(f"Renamed folder: {old_path} -> {new_path}")
                except OSError as e:
                    print(f"Error renaming folder {old_path}: {e}")


if __name__ == "__main__":
    target_directory = str(input("Input the directory path: "))
    prefix_to_remove = str(input("What text do we need to remove: "))

    remove_prefix_from_items(target_directory, prefix_to_remove)
