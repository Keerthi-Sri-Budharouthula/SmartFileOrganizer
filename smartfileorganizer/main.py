
from organizer import organize_files

def main():
    print("==============================")
    print("     SMART FILE ORGANIZER")
    print("==============================")

    folder = input("Enter folder path: ")

    print("\nStarting automation...\n")

    organize_files(folder)

    print("\nFile organization completed!")

if __name__ == "__main__":
    main()
