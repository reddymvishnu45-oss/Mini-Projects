import os 
import shutil
import traceback

CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Code": [".py", ".java", ".cpp", ".html", ".js", ".css"],
    "Datasets": [".csv", ".xlsx", ".json", ".xls"],
    "Applications": [".exe", ".msi", ".apk"]
}


def get_category(extension):
    for category,extensions in CATEGORIES.items():
        if extension in extensions:
            return category

    return 'Others'

def file_organizer(folder_path):
    organized = 0
    skipped = 0
    failed = 0

    try:
        if not os.path.exists(folder_path):
            raise FileNotFoundError("The Specified path does not exist. ")

        if not os.path.isdir(folder_path):
            raise NotADirectoryError("The specified path is not a folder. ")

        files = os.listdir(folder_path)

        print("\n Starting file organization.....\n")

        for filename in files:

            source = os.path.join(folder_path,filename)

            try :
                if not os.path.isfile(source) or os.path.islink(source):
                    continue

                if os.path.samefile(source,__file__):
                    continue

                name , extension = os.path.splitext(filename)

                category = get_category(extension.lower())

                destination_folder = os.path.join(
                    folder_path,category
                )

                os.makedirs(destination_folder , exist_ok = True)

                destination = os.path.join(
                    destination_folder,filename
                )

                counter = 1

                while os.path.exists(destination):
                    new_filename = f'{name}_{counter}{extension}'

                    destination = os.path.join(
                        destination_folder, new_filename
                    )

                    counter += 1

                shutil.move(source,destination)

                print(
                    f'[SUCCESS] {filename}->'
                    f'{category}/{os.path.basename(destination)}'
                )

                organized += 1

            except PermissionError as e:
                print(f'[PERMISSION ERROR] {filename}: {e}')
                failed += 1
            
            except FileNotFoundError as e:
                print(f'[FILE NOT FOUND] {filename}: {e}')
                failed += 1

            except shutil.Error as e:
                print(f'[MOVE ERROR] {filename}: {e}')
                failed += 1

            except OSError as e:
                print(f'[SYSTEM ERROR] {filename}: {e}')
                failed += 1

            except Exception as e:
                print(f'[UNEXPECTED ERROR] {filename}: {e}')
                failed += 1
            
    except FileNotFoundError as e:
        print(f'[ERROR] {e}')

    except NotADirectoryError as e:
        print(f'[ERROR] {e}')
    
    except PermissionError as e:
        print(f'[ACCESE DENIED] {e}')

    except OSError as e:
        print(f'[SYSTEM ERROR] {e}')

    except Exception as e:
        print(f'[UNEXCEPTED ERROR] {e}')

    finally:
        print("\n" + "=" * 45)
        print("           ORGANIZATION SUMMARY")
        print("=" * 45)
        print(f"Files organized : {organized}")
        print(f"Files failed    : {failed}")
        print("=" * 45)

def main():

    print("=" * 45)
    print("          AUTOMATIC FILE ORGANIZER")
    print("=" * 45)

    try: 
        folder_path = input("\nEnter folder path: ").strip().strip('"')

        if not folder_path:
            raise ValueError("Folder path cannot be empty")

        folder_path = os.path.abspath(
            os.path.expanduser(folder_path)
        )

        file_organizer(folder_path)

    except ValueError as e:
        print(f"[INVALID INPUT] {e}")

    except KeyboardInterrupt:
        print("\n[CANCELLED] Operation stopped by user.")

    except Exception as e:
        print(f"[ERROR] {e}")


    finally:
        print("\nProgram terminated.")


if __name__ == '__main__':
    main()

        
