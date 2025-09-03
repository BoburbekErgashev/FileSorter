import os, shutil, pathlib


categories = {
    "IMAGES" : [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".svg"],
    "DOCUMENTS" : [".doc", ".docx", ".txt", ".odt", ".rtf"],
    "PDFS" : [".pdf"],
    "SPREADSHEETS" : [".xls", ".xlsx", ".csv", ".ods"],
    "PRESENTATIONS" : [".ppt", ".pptx", ".odp"],
    "AUDIO" : [".mp3", ".wav", ".ogg", ".flac", ".m4a"],
    "VIDEO" : [".mp4", ".avi", ".mov", ".mkv", ".wmv"],
    "ARCHIVES" : [".zip", ".rar", ".7z", ".tar", ".gz"],
    "CODE" : [".py", ".js", ".html", ".css", ".java", ".c", ".cpp", ".php"],
    "EXECUTABLES" : [".exe", ".msi", ".apk", ".bat", ".sh"]
}


def sort(given_path):
    for filename in os.listdir(given_path):
        moved = False
        file_path = os.path.join(given_path, filename)
        if os.path.isdir(file_path):
            continue
        extension = os.path.splitext(filename)[1].lower()
        for category in categories:
            if extension in categories[category]:
                category_folder = os.path.join(given_path, category)
                if not os.path.exists(category_folder):
                    os.mkdir(category_folder)
                shutil.move(file_path, os.path.join(category_folder, filename))
                moved = True
                break
        if not moved:
            other_folder = os.path.join(given_path, "OTHERS")
            if not os.path.exists(other_folder):
                os.mkdir(other_folder)
            shutil.move(file_path, os.path.join(other_folder, filename))
    print("\033[92mDONE\033[0m")


if __name__ == '__main__':
    folder = pathlib.Path(input("Enter Directory: "))
    if not folder.exists():
        print("\033[91mERROR! Path is wrong or does not exist\033[0m")
    else:
        print(f"\033[92mSorting {folder}\033[0m")
        sort(folder)
