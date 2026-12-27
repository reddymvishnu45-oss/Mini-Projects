
import io
import zipfile
import tokenize

from pathlib import PurePosixPath
from analyzer import analyze_code


IGNORE_FOLDERS = {
    ".git", ".venv", "venv",
    "__pycache__", "node_modules"
}

MAX_FILE_SIZE = 2 * 1024 * 1024
MAX_TOTAL_SIZE = 25 * 1024 * 1024
MAX_FILES = 200


def decode_source(data):

    encoding, _ = tokenize.detect_encoding(
        io.BytesIO(data).readline
    )

    return data.decode(encoding)


def is_python_entry(info):

    path = PurePosixPath(
        info.filename.replace("\\", "/")
    )

    return (
        not info.is_dir()
        and path.suffix.lower() == ".py"
        and not any(
            part in IGNORE_FOLDERS
            for part in path.parts
        )
        and not path.is_absolute()
        and ".." not in path.parts
    )


class FileProcessor:

    def __init__(self):

        self.reports = []
        self.errors = []
        self.processed = 0
        self.total_size = 0

    def validate_limits(self, size):

        if size > MAX_FILE_SIZE:

            raise ValueError("File exceeds 2 MB.")

        if self.processed >= MAX_FILES:

            raise ValueError("Maximum file limit reached.")

        if self.total_size + size > MAX_TOTAL_SIZE:

            raise ValueError("Total source size exceeds 25 MB.")

    def process_source(self, filename, data):

        self.validate_limits(len(data))

        self.processed += 1
        self.total_size += len(data)

        try:

            source = decode_source(data)

            self.reports.append(
                analyze_code(filename, source)
            )

        except SyntaxError as e:

            self.errors.append(
                f"{filename}: Syntax error on line "
                f"{e.lineno}: {e.msg}"
            )

        except Exception as e:

            self.errors.append(
                f"{filename}: {type(e).__name__}: {e}"
            )

    def process_zip_entry(self, archive, info, archive_name):

        if info.file_size > MAX_FILE_SIZE:

            self.errors.append(
                f"{info.filename}: File exceeds 2 MB."
            )

            return

        self.validate_limits(info.file_size)

        with archive.open(info) as file:

            data = file.read(MAX_FILE_SIZE + 1)

        self.process_source(
            f"{archive_name}/{info.filename}",
            data
        )

    def process_zip(self, uploaded_file):

        with zipfile.ZipFile(
            io.BytesIO(uploaded_file.getvalue())
        ) as archive:

            entries = archive.infolist()

            if len(entries) > 2000:

                raise ValueError("Too many ZIP entries.")

            for info in entries:

                if is_python_entry(info):

                    self.process_zip_entry(
                        archive,
                        info,
                        uploaded_file.name
                    )

    def process_upload(self, uploaded_file):

        if uploaded_file.size > MAX_TOTAL_SIZE:

            raise ValueError("Upload exceeds 25 MB.")

        name = uploaded_file.name.lower()

        if name.endswith(".py"):

            self.process_source(
                uploaded_file.name,
                uploaded_file.getvalue()
            )

        elif name.endswith(".zip"):

            self.process_zip(uploaded_file)

        else:

            raise ValueError("Unsupported file format.")


def process_files(uploaded_files):

    processor = FileProcessor()

    for uploaded_file in uploaded_files:

        try:

            processor.process_upload(uploaded_file)

        except Exception as e:

            processor.errors.append(
                f"{uploaded_file.name}: "
                f"{type(e).__name__}: {e}"
            )

    return processor.reports, processor.errors
