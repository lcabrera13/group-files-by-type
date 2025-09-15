# Group files by type: create folders for each extension and move files
import os
import shutil


def group_files_by_type(path, folder_config):
    """
    Groups files by type according to folder configuration

    Args:
        path (str): Path to the directory containing files to organize
        folder_config (dict): Dictionary where keys are folder names and values are lists of extensions
                              Example: {"images": ["jpg", "png", "gif"], "documents": ["pdf", "docx", "txt"]}
    """
    # Create a reverse mapping from extension to folder name
    extension_to_folder = {}
    for folder_name, extensions in folder_config.items():
        for ext in extensions:
            extension_to_folder[ext.lower()] = folder_name

    # Group files by their target folders
    files_by_folder = {}
    for filename in os.listdir(path):
        full_path = os.path.join(path, filename)
        if os.path.isfile(full_path):
            ext = os.path.splitext(filename)[1].lower()
            if ext.startswith('.'):
                ext = ext[1:]  # remove dot

            # Find the target folder for this extension
            target_folder = extension_to_folder.get(ext, 'others')

            if target_folder not in files_by_folder:
                files_by_folder[target_folder] = []
            files_by_folder[target_folder].append(filename)

    # Create folders and move files
    for folder_name, files in files_by_folder.items():
        folder_path = os.path.join(path, folder_name)
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)
            print(f"Created folder: {folder_name}")

        for filename in files:
            src = os.path.join(path, filename)
            dst = os.path.join(folder_path, filename)
            shutil.move(src, dst)
            print(f"Moved {filename} to {folder_name} folder")


if __name__ == "__main__":
    # Configuration: Define folders and their accepted extensions
    folder_config = {
        "images": ["jpg", "jpeg", "png", "gif", "bmp", "tiff", "svg", "webp"],
        "documents": ["pdf", "doc", "docx", "txt", "rtf", "odt", "xls", "xlsx", "ppt", "pptx"],
        "videos": ["mp4", "avi", "mkv", "mov", "wmv", "flv", "webm", "m4v"],
        "audio": ["mp3", "wav", "flac", "aac", "ogg", "m4a", "wma"],
        "archives": ["zip", "rar", "7z", "tar", "gz", "bz2", "xz"],
        "code": ["py", "js", "html", "css", "cpp", "c", "java", "php", "rb", "go", "rs"],
        "executables": ["exe", "msi", "deb", "rpm", "dmg", "pkg", "app"]
    }

    # Change this path if needed
    target_path = r'HERE_PATH'

    print("Starting file organization...")
    group_files_by_type(target_path, folder_config)
    print("Files have been grouped by type and moved to their respective folders.")
