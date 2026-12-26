
import os
import hashlib
import traceback


def calculate_hash(file_path):

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:

        while True:

            chunk = file.read(8192)

            if not chunk:
                break

            sha256.update(chunk)

    return sha256.hexdigest()


def format_size(size):

    for unit in ["B", "KB", "MB", "GB", "TB"]:

        if size < 1024 or unit == "TB":
            return f"{size:.2f} {unit}"

        size /= 1024


def display_error(error):
    print(f"[{type(error).__name__}] {error}")
    traceback.print_exc()


def find_duplicates(folder_path):

    file_hashes = {}
    scanned = 0
    duplicates = 0
    failed = 0
    skipped = 0
    wasted_space = 0

    def handle_walk_error(error):
        nonlocal failed
        failed += 1
        print(f"[DIRECTORY ERROR] {error}")

    try:

        if not os.path.exists(folder_path):
            raise FileNotFoundError(
                "The specified path does not exist."
            )

        if not os.path.isdir(folder_path):
            raise NotADirectoryError(
                "The specified path is not a folder."
            )

        print("\nScanning files...\n")

        for root, directories, files in os.walk(
            folder_path, onerror=handle_walk_error
        ):

            for filename in files:

                file_path = os.path.join(root, filename)

                try:

                    # Skip symbolic links
                    if os.path.islink(file_path):
                        skipped += 1
                        continue

                    if not os.path.isfile(file_path):
                        skipped += 1
                        continue

                    file_size = os.path.getsize(file_path)

                    file_hash = calculate_hash(file_path)

                    scanned += 1

                    if file_hash in file_hashes:

                        duplicates += 1
                        wasted_space += file_size

                        print("[DUPLICATE FOUND]")
                        print(f"Original  : {file_hashes[file_hash]}")
                        print(f"Duplicate : {file_path}")
                        print(f"Size      : {format_size(file_size)}")
                        print("-" * 50)

                    else:

                        file_hashes[file_hash] = file_path

                except Exception as e:

                    failed += 1

                    print(f"\nFailed file: {file_path}")
                    display_error(e)

    except Exception as e:

        display_error(e)

    finally:

        print("\n" + "=" * 50)
        print("             SCANNING SUMMARY")
        print("=" * 50)

        print(f"Files scanned    : {scanned}")
        print(f"Unique files     : {len(file_hashes)}")
        print(f"Duplicate files  : {duplicates}")
        print(f"Items skipped    : {skipped}")
        print(f"Errors           : {failed}")
        print(f"Duplicate size   : {format_size(wasted_space)}")

        print("=" * 50)


def main():

    print("=" * 50)
    print("           DUPLICATE FILE DETECTOR")
    print("=" * 50)

    try:

        folder_path = input(
            "\nEnter folder path: "
        ).strip().strip('"')

        if not folder_path:
            raise ValueError("Folder path cannot be empty.")

        folder_path = os.path.abspath(
            os.path.expanduser(folder_path)
        )

        find_duplicates(folder_path)

    except KeyboardInterrupt:

        print("\n[CANCELLED] Operation stopped by user.")

    except Exception as e:

        display_error(e)

    finally:

        print("\nProgram terminated.")


if __name__ == "__main__":
    main()
