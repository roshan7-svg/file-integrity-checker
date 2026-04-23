import hashlib
import json
import os

HASH_FILE = "hashes.json"

# 🔹 Calculate file hash
def calculate_hash(file_path):
    hash_algo = hashlib.sha256()
    try:
        with open(file_path, 'rb') as f:
            while chunk := f.read(4096):
                hash_algo.update(chunk)
        return hash_algo.hexdigest()
    except FileNotFoundError:
        return None


# 🔹 Load stored hashes
def load_hashes():
    if os.path.exists(HASH_FILE):
        with open(HASH_FILE, 'r') as f:
            return json.load(f)
    return {}


# 🔹 Save hashes
def save_hashes(data):
    with open(HASH_FILE, 'w') as f:
        json.dump(data, f, indent=4)


# 🔹 Add file
def add_file(file_path):
    file_path = file_path.strip().strip('"')
    hashes = load_hashes()
    file_hash = calculate_hash(file_path)

    if file_hash:
        hashes[file_path] = file_hash
        save_hashes(hashes)
        print(f"✅ File added: {file_path}")
    else:
        print("❌ File not found.")


# 🔹 Check integrity
def check_files():
    hashes = load_hashes()

    if not hashes:
        print("⚠️ No files are being monitored.")
        return

    for file_path, old_hash in hashes.items():
        new_hash = calculate_hash(file_path)

        if not new_hash:
            print(f"⚠️ {file_path} not found!")
        elif new_hash == old_hash:
            print(f"✅ {file_path} is unchanged.")
        else:
            print(f"🚨 {file_path} has been modified!")


# 🔹 Show files
def show_files():
    hashes = load_hashes()

    if not hashes:
        print("📂 No files monitored.")
    else:
        print("\n📂 Monitored Files:")
        for file in hashes:
            print(f"- {file}")


# 🔹 Remove file
def remove_file(file_path):
    file_path = file_path.strip().strip('"')
    hashes = load_hashes()

    if file_path in hashes:
        del hashes[file_path]
        save_hashes(hashes)
        print(f"🗑️ Removed: {file_path}")
    else:
        print("❌ File not found in monitored list.")


# 🔹 Main menu
def main():
    while True:
        print("\n===== File Integrity Checker =====")
        print("1. Add File")
        print("2. Check Integrity")
        print("3. Show Files")
        print("4. Remove File")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            path = input("Enter file path: ")
            add_file(path)

        elif choice == '2':
            check_files()

        elif choice == '3':
            show_files()

        elif choice == '4':
            path = input("Enter file path to remove: ")
            remove_file(path)

        elif choice == '5':
            print("Exiting...")
            break

        else:
            print("❌ Invalid choice")


if __name__ == "__main__":
    main()