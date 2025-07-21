from .messages import (
    RADAR,
    LOGBOOK,
    UPDATE,
    EXTENDED,
    CLAMSCAN_RECURSIVE_TITLE,
    CLAMSCAN_RECURSIVE_SUBTITLE,
    DETECT_POTENTIALLY_UNWANTED_APPLICATIONS,
    DETECT_SENSITIVE_DATA,
    SOCIAL_SECURITY_NUMBERS_AND_CREDIT_CARD_DETAILS,
    CLAMSCAN_HEURISTIC_ALERTS_TITLE,
    DELETE_LOGS_AUTOMATICALLY_ON_EXIT,
    UPDATE_MALWARE_DATABASE_AT_LAUNCH,
    ADDITIONAL_DATABASES,
    ADDITIONAL_DATABASES_SUBTITLE,
    HIGH_FALSE_POSITIVE,
    SECURITEINFO_SUBTITLE,
)

"""
IMPORTANT:
- If you add, remove, or rename any keys in the schema below,
  make sure to update `DEFAULT_PREFERENCES` inside `stores_config.py` accordingly.
"""

# --- Groups ---

RADAR_SCAN_OPTIONS_GROUP = {
    "rows": [
        {
            "key": "clamscan.recursive",
            "title": CLAMSCAN_RECURSIVE_TITLE,
            "subtitle": CLAMSCAN_RECURSIVE_SUBTITLE,
        },
        {
            "key": "clamscan.detect_pua",
            "title": DETECT_POTENTIALLY_UNWANTED_APPLICATIONS,
        },
        {
            "key": "clamscan.detect_structured",
            "title": DETECT_SENSITIVE_DATA,
            "subtitle": SOCIAL_SECURITY_NUMBERS_AND_CREDIT_CARD_DETAILS,
        },
        {"key": "clamscan.heuristic_alerts", "title": CLAMSCAN_HEURISTIC_ALERTS_TITLE},
    ],
}

LOGBOOK_SETTINGS_GROUP = {
    "rows": [
        {"key": "logbook.delete_on_exit", "title": DELETE_LOGS_AUTOMATICALLY_ON_EXIT}
    ],
}

UPDATE_SETTINGS_GROUP = {
    "rows": [
        {
            "key": "update.auto_update_on_start",
            "title": UPDATE_MALWARE_DATABASE_AT_LAUNCH,
        }
    ],
}

FRESHCLAM_DATABASE_SETTINGS_GROUP = {
    "title": ADDITIONAL_DATABASES,
    "subtitle": ADDITIONAL_DATABASES_SUBTITLE,
    "rows": [
        {"key": "freshclam.use_ditekshen", "title": "Ditekshen"},
        {"key": "freshclam.use_interserver", "title": "Interserver"},
        {"key": "freshclam.use_linux_malware_detect", "title": "Linux Malware Detect"},
        {"key": "freshclam.use_sanesecurity", "title": "Sanesecurity"},
        {"key": "freshclam.use_bofhland", "title": "Bofhland"},
        {"key": "freshclam.use_foxhole", "title": "Foxhole"},
        {
            "key": "freshclam.use_foxhole_extended",
            "title": f"Foxhole {EXTENDED}",
            "subtitle": HIGH_FALSE_POSITIVE,
        },
        {"key": "freshclam.use_porcupine", "title": "Porcupine"},
        {"key": "freshclam.use_winnow", "title": "Winnow"},
        {
            "key": "freshclam.use_securiteinfo",
            "title": "SecuriteInfo",
            "subtitle": SECURITEINFO_SUBTITLE,
            "disabled": True,
        },
        {"key": "freshclam.use_twinclams", "title": "TwinClams"},
        {"key": "freshclam.use_urlhaus", "title": "URLhaus"},
    ],
}

# --- Pages ---

RADAR_PAGE = {
    "title": RADAR,
    "icon": "find-location-symbolic",
    "groups": [RADAR_SCAN_OPTIONS_GROUP],
}

LOGBOOK_PAGE = {
    "title": LOGBOOK,
    "icon": "x-office-document-symbolic",
    "groups": [LOGBOOK_SETTINGS_GROUP],
}

UPDATE_PAGE = {
    "title": UPDATE,
    "icon": "view-refresh-symbolic",
    "groups": [UPDATE_SETTINGS_GROUP, FRESHCLAM_DATABASE_SETTINGS_GROUP],
}

# --- Combined Structure ---

PREFERENCES_STRUCTURE = [
    RADAR_PAGE,
    LOGBOOK_PAGE,
    UPDATE_PAGE,
]
