import os
import shutil
from pathlib import Path

DIRECTORIES = {
    "Documents": [".pdf", ".rtf", ".txt", ".docx", ".doc", ".xlsx"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".svg"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".tar", ".rar", ".7z"],
    "Code": [".py", ".html", ".css", ".js", ".cpp", ".c", ".java"]
}

def organize_folder(target_path):
    path = Path(target_path)
    for item in path.iterdir():
        if item.is_dir() or item.name == __file__:
            continue
        file_ext = item.suffix.lower()
        for category, extensions in DIRECTORIES.items():
            if file_ext in extensions:
                dest_dir = path / category
                dest_dir.mkdir(exist_ok=True)
                shutil.move(str(item), str(dest_dir / item.name))
                print(f"Moved: {item.name} -> {category}/")

if __name__ == "__main__":
    organize_folder('.')
