import subprocess


def run_command(command):
    """Run a shell command."""
    try:
        subprocess.run(command, check=True, shell=True)
    except subprocess.CalledProcessError as e:
        print(f"Error executing command: {e}")
        return False
    return True


def set_sorting_defaults():
    """Set sorting by 'Kind' as default for all new folders."""
    print("Setting default sorting by 'Kind'...")
    commands = [
        "defaults write com.apple.finder FXPreferredGroupBy -string 'Kind'",
        "defaults write com.apple.finder FXPreferredSortBy -int 1",
    ]

    for command in commands:
        if not run_command(command):
            return False
    return True


def delete_ds_store_files():
    """Delete all .DS_Store files from the file system."""
    print("Deleting all .DS_Store files...")
    return run_command("find / -name '.DS_Store' -delete")


def restart_finder():
    """Restart Finder to apply changes."""
    print("Restarting Finder...")
    return run_command("killall Finder")


def main():
    # Set sorting preferences for all folders
    if not set_sorting_defaults():
        print("Failed to set default sorting preferences.")
        return

    # Delete all .DS_Store files
    if not delete_ds_store_files():
        print("Failed to delete .DS_Store files.")
        return

    # Restart Finder to apply changes
    if not restart_finder():
        print("Failed to restart Finder.")
        return

    print("Sorting by 'Kind' applied successfully to all folders!")


if __name__ == "__main__":
    main()
