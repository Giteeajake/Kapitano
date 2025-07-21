import os
import shutil
import tempfile


def atomic_write_text_file(path: str, lines: list[str], encoding: str = "utf-8"):
    """Write lines to path atomically."""
    dir_name = os.path.dirname(path)
    with tempfile.NamedTemporaryFile(
        "w", dir=dir_name, delete=False, encoding=encoding
    ) as tmpfile:
        for line in lines:
            tmpfile.write(line)
        temp_path = tmpfile.name

    try:
        shutil.move(temp_path, path)
    except Exception:
        os.remove(temp_path)
        raise
