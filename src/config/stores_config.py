from .paths_config import CLAMAV_DATABASE_DIR

DEFAULT_FRESHCLAM_CONFIG = {
    "DatabaseMirror": "database.clamav.net",
    "DatabaseDirectory": CLAMAV_DATABASE_DIR,
}

DEFAULT_PREFERENCES = {
    "radar": {
        "notify_on_scan_end": "true"
    },
    "clamscan": {
        "recursive": "false",
        "detect_pua": "false",
        "detect_structured": "false",
        "heuristic_alerts": "true",
    },
    "logbook": {
        "delete_on_exit": "false"
    },
    "freshclam": {
        "auto_update_on_start": "true"
    }
}
