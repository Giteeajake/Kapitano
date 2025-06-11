from .paths_config import CLAMAV_DATABASE_DIR

DEFAULT_FRESHCLAM_CONFIG = {
    "DatabaseMirror": "database.clamav.net",
    "DatabaseDirectory": CLAMAV_DATABASE_DIR,
}

DEFAULT_PREFERENCES = {
    "languages": {"old": "44", "new": "33"},
    "network": {
        "new retry": "44",
    },
}
