"""Automatic File Backup System — standard-library Python."""
import os
import shutil
import stat
import tempfile
import time
import traceback
from datetime import datetime
from pathlib import Path


def read_path(prompt):
    value = input(prompt).strip().strip('"')
    if not value:
        raise ValueError("Path cannot be empty.")
    return Path(value).expanduser().resolve()


def is_link(path):
    # Skip symlinks and (on supported Windows/Python versions) junctions.
    return path.is_symlink() or getattr(os.path, "isjunction", lambda p: False)(path)


def validate_paths(source, destination):
    source = source.resolve()
    destination = destination.resolve()
    if not source.is_dir():
        raise NotADirectoryError(f"Source folder does not exist: {source}")
    if destination == source or source in destination.parents:
        raise ValueError("Backup destination must be outside the source folder.")
    if destination.exists() and not destination.is_dir():
        raise NotADirectoryError(f"Backup destination is not a folder: {destination}")
    destination.mkdir(parents=True, exist_ok=True)
    return source, destination


def backup_files(source, destination):
    source, destination = validate_paths(source, destination)

    # Create a unique snapshot so earlier backups are never overwritten.
    stamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    snapshot = Path(tempfile.mkdtemp(
        prefix=f"{source.name or 'source'}_{stamp}_", dir=destination
    ))
    data = snapshot / "files"
    data.mkdir()
    report = snapshot / "backup_status.txt"
    report.write_text("INCOMPLETE — backup has not finished.\n", encoding="utf-8")

    copied = 0
    skipped = 0
    failed = 0
    total_bytes = 0

    def walk_error(error):
        nonlocal failed
        failed += 1
        print(f"[DIRECTORY ERROR] {error}")

    print(f"\nStarting backup: {source}")
    print(f"Destination: {snapshot}\n")

    for root, directories, files in os.walk(
        source, topdown=True, onerror=walk_error, followlinks=False
    ):
        root = Path(root)
        for name in directories[:]:
            if is_link(root / name):
                directories.remove(name)
                skipped += 1
                print(f"[SKIPPED LINK] {root / name}")

        relative_folder = root.relative_to(source)
        target_folder = data / relative_folder

        try:
            target_folder.mkdir(parents=True, exist_ok=True)
        except OSError as error:
            failed += 1
            print(f"[DIRECTORY ERROR] {target_folder}: {error}")
            directories.clear()
            continue

        for filename in files:
            original = root / filename
            relative_file = original.relative_to(source)
            target = target_folder / filename
            temporary = None

            try:
                if is_link(original):
                    skipped += 1
                    print(f"[SKIPPED LINK] {relative_file}")
                    continue

                if not stat.S_ISREG(original.stat().st_mode):
                    skipped += 1
                    print(f"[SKIPPED SPECIAL FILE] {relative_file}")
                    continue

                # Copy into a temporary file first; incomplete copies are
                # never presented under the final file name.
                with tempfile.NamedTemporaryFile(
                    dir=target_folder, prefix=".copy_", delete=False
                ) as handle:
                    temporary = Path(handle.name)

                shutil.copy2(original, temporary)
                size = temporary.stat().st_size
                os.replace(temporary, target)
                temporary = None

                copied += 1
                total_bytes += size
                print(f"[SUCCESS] {relative_file}")

            except PermissionError as error:
                failed += 1
                print(f"[PERMISSION ERROR] {relative_file}: {error}")

            except FileNotFoundError as error:
                failed += 1
                print(f"[FILE NOT FOUND] {relative_file}: {error}")

            except OSError as error:
                failed += 1
                print(f"[SYSTEM ERROR] {relative_file}: {error}")

            except Exception as error:
                failed += 1
                print(f"[{type(error).__name__}] {relative_file}: {error}")
                traceback.print_exc()

            finally:
                if temporary is not None:
                    try:
                        temporary.unlink(missing_ok=True)
                    except OSError as error:
                        print(f"[CLEANUP WARNING] {temporary}: {error}")

    status = "COMPLETE" if failed == 0 and skipped == 0 else "COMPLETED WITH WARNINGS"
    summary = (
        f"Status        : {status}\n"
        f"Source        : {source}\n"
        f"Backup folder : {snapshot}\n"
        f"Files copied  : {copied}\n"
        f"Items skipped : {skipped}\n"
        f"Errors        : {failed}\n"
        f"Data copied   : {total_bytes / (1024 ** 2):.2f} MB\n"
    )
    report.write_text(summary, encoding="utf-8")

    print("\n" + "=" * 50)
    print("                 BACKUP SUMMARY")
    print("=" * 50)
    print(summary, end="")
    print(f"Report        : {report}")
    print("=" * 50)
    return snapshot


def main():
    print("=" * 50)
    print("           AUTOMATIC FILE BACKUP SYSTEM")
    print("=" * 50)
    print("1. Backup once")
    print("2. Repeat backup at an interval")
    print("3. Exit")

    try:
        choice = input("Enter choice: ").strip()
        if choice == "3":
            return
        if choice not in ("1", "2"):
            raise ValueError("Invalid menu choice.")

        source = read_path("Enter source folder: ")
        destination = read_path("Enter backup destination: ")
        validate_paths(source, destination)

        if choice == "1":
            backup_files(source, destination)
        else:
            minutes = int(input("Backup interval in minutes: "))
            if minutes < 1:
                raise ValueError("Interval must be at least one minute.")

            print("\nAutomatic mode is running. Press Ctrl+C to stop.")
            while True:
                try:
                    backup_files(source, destination)
                except Exception as error:
                    print(f"[BACKUP ERROR] {type(error).__name__}: {error}")
                    traceback.print_exc()
                print(f"\nWaiting {minutes} minute(s) before next backup...")
                time.sleep(minutes * 60)

    except (KeyboardInterrupt, EOFError):
        print("\n[CANCELLED] Backup stopped by user.")
        print("Check backup_status.txt before relying on an interrupted snapshot.")

    except Exception as error:
        print(f"[{type(error).__name__}] {error}")
        traceback.print_exc()

    finally:
        print("\nProgram terminated.")


if __name__ == "__main__":
    main()
