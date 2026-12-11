
import os
import shutil

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Music": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".7z", ".tar"]
}


def organize_files(source_folder):
    if not os.path.isdir(source_folder):
        print("Invalid folder path!")
        return

    for filename in os.listdir(source_folder):
        file_path = os.path.join(source_folder, filename)

        if not os.path.isfile(file_path):
            continue

        extension = os.path.splitext(filename)[1].lower()

        category = "Others"

        for folder, extensions in FILE_TYPES.items():
            if extension in extensions:
                category = folder
                break

        destination_folder = os.path.join(
            source_folder, category
        )

        os.makedirs(destination_folder, exist_ok=True)

        destination = os.path.join(
            destination_folder, filename
        )

        # Prevent overwriting duplicate files
        name, ext = os.path.splitext(filename)
        counter = 1

        while os.path.exists(destination):
            new_name = f"{name}_{counter}{ext}"
            destination = os.path.join(
                destination_folder, new_name
            )
            counter += 1

        shutil.move(file_path, destination)

        print(f"Organized: {filename} -> {category}")


if __name__ == "__main__":
    folder = input("Enter folder path: ")
    organize_files(folder)
