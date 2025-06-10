from .paths_config import CLAMAV_DATABASE_DIR
from .process import report_result, run_async_process


def scan(target: list[str], callback: callable) -> None:
    if not target:
        report_result(callback, False, "No files to scan")
        return

    command_args = [
        "clamscan",
        "--no-summary", # Disable summary at end of scanning
        "-i", # Only print infected files
        "-r", # Scan subdirectories recursively
        "-d", # Load virus database from sandbox
        CLAMAV_DATABASE_DIR
    ]
    command_args += target

    run_async_process(command_args, callback)


def extract_infections_from_scan_result(message: str) -> list:
    infections = []
    for line in message.strip().splitlines():
        if line.endswith("FOUND"):
            filepath, virus = line.rsplit(":", 1)
            infections.append({
                "file": filepath.strip(),
                "signature": virus.replace("FOUND", "").strip()
            })

    return infections
