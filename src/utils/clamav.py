from .paths_config import CLAMAV_DATABASE_DIR
from .process import report_result, run_async_process


def scan(target: list[str], callback: callable):
    if not target:
        report_result(callback, False, "No files to scan")
        return

    command_args = [
        "clamscan",
        "-i", # Only print infected files
        "-r", # Scan subdirectories recursively
        "-d", # Load virus database from sandbox
        CLAMAV_DATABASE_DIR
    ]
    command_args += target

    run_async_process(command_args, callback)

