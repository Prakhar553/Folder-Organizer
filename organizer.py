import os
import shutil
import sys

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Archives": [".zip", ".rar"],
    "Code": [".py", ".cpp", ".java", ".js"]
}

def get_category(extension):
    for category, extensions in FILE_TYPES.items():
        if extension in extensions:
            return category
    return "Others"

def organize_folder(path):
    if not os.path.exists(path):
        print("❌ Error: Folder does not exist.")
        return

    files = os.listdir(path)
    moved = 0

    for file in files:
        file_path = os.path.join(path, file)

        if os.path.isfile(file_path):
            _, ext = os.path.splitext(file)
            category = get_category(ext.lower())

            category_path = os.path.join(path, category)
            os.makedirs(category_path, exist_ok=True)

            try:
                shutil.move(file_path, category_path)
                moved += 1
            except Exception as e:
                print(f"⚠️ Could not move {file}: {e}")

    print(f"✅ Organization complete. {moved} files moved.")

def main():
    if len(sys.argv) != 2:
        print("Usage: python organizer.py <folder_path>")
        return

    folder_path = sys.argv[1]
    organize_folder(folder_path)

if __name__ == "__main__":
    main()