import hashlib
import os


def split_file(filepath, chunk_size_mb):
    chunk_size = chunk_size_mb * 1024 * 1024
    filename = os.path.basename(filepath)
    folder = os.path.dirname(filepath)

    split_folder = os.path.join(folder, f"splits_{filename}")
    os.makedirs(split_folder, exist_ok=True)

    part_num = 0
    with open(filepath, "rb") as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            part_filename = os.path.join(split_folder, f"{filename}.part{part_num:03d}")
            with open(part_filename, "wb") as pf:
                pf.write(chunk)
            print(f"✅ Created: {part_filename}")
            part_num += 1

    print(f"\n🎉 Done! File split into {part_num} parts in folder: {split_folder}")


def join_files(folder_path):
    parts = sorted(f for f in os.listdir(folder_path) if ".part" in f)
    if not parts:
        print("❌ No .part* files found in the specified folder.")
        return

    base_name = parts[0].split(".part")[0]
    output_path = os.path.join(folder_path, base_name)

    with open(output_path, "wb") as output:
        for part in parts:
            part_path = os.path.join(folder_path, part)
            with open(part_path, "rb") as pf:
                output.write(pf.read())
            print(f"🧩 Added: {part}")

    print(f"\n🎉 Done! Final file assembled at: {output_path}")


def compare_files(file1, file2):
    def get_sha256(filepath):
        sha256 = hashlib.sha256()
        with open(filepath, "rb") as f:
            for block in iter(lambda: f.read(65536), b""):
                sha256.update(block)
        return sha256.hexdigest()

    hash1 = get_sha256(file1)
    hash2 = get_sha256(file2)

    print(f"\n🔍 SHA256 of original file:  {hash1}")
    print(f"🔍 SHA256 of assembled file: {hash2}")

    if hash1 == hash2:
        print("✅ Files are identical! Everything went perfectly.")
    else:
        print("❌ Files differ. Check the parts or file size.")


def main():
    print("=== 🔧 File Splitter & Joiner ===\n")

    action = int(
        input("""What do you want to do? (Enter option number):
    1 -> Split file into parts
    2 -> Join file parts back together
    3 -> Compare file hashes
    Your choice: """)
    )

    if action == 1:
        filepath = input("Enter the path to the file you want to split: ").strip()
        if not os.path.isfile(filepath):
            print("❌ File not found.")
            return
        size_str = input("Size of each part in MB (for example, 500): ").strip()
        try:
            size_mb = int(size_str)
            split_file(filepath, size_mb)
        except ValueError:
            print("❌ Invalid size format.")
    elif action == 2:
        folder = input("Enter path to the folder containing .part files: ").strip()
        if not os.path.isdir(folder):
            print("❌ Папка не найдена.")
            return
        join_files(folder)
    elif action == 3:
        file1 = input("Enter path to the first file to hash check: ").strip()
        if not os.path.isfile(file1):
            print("❌ First file not found.")
            return
        file2 = input("Enter path to the second file to hash check: ").strip()
        if not os.path.isfile(file2):
            print("❌ Second file not found.")
            return
        compare_files(file1, file2)
    else:
        print("❌ Unknown command. Please enter a valid command option number.")


if __name__ == "__main__":
    main()
