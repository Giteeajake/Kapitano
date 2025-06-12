from .i18n import _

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
            "title": _("Scan directories recursively"),
            "mode": "switch",
        },
        {
            "key": "clamscan.detect_pua",
            "title": _("Detect potentially unwanted applications"),
            "mode": "switch",
        },
        {
            "key": "clamscan.detect_structured",
            "title": _("Detect sensitive data"),
            "subtitle": _("Social Security Numbers and credit card details"),
            "mode": "switch",
        },
        {
            "key": "clamscan.heuristic_alerts",
            "title": _("Enable heuristic alerting"),
            "mode": "switch",
        },
    ],
}

LOGBOOK_SETTINGS_GROUP = {
    "rows": [
        {
            "key": "logbook.delete_on_exit",
            "title": _("Delete logs automatically on exit"),
            "mode": "switch",
        }
    ],
}

UPDATE_SETTINGS_GROUP = {
    "rows": [
        {
            "key": "freshclam.auto_update_on_start",
            "title": _("Update malware database at startup"),
            "mode": "switch",
        },
    ],
}


# --- Pages ---

RADAR_PAGE = {
    "title": _("Radar"),
    "icon": "find-location-symbolic",
    "groups": [
        RADAR_SCAN_OPTIONS_GROUP,
    ],
}

LOGBOOK_PAGE = {
    "title": _("Logbook"),
    "icon": "x-office-document-symbolic",
    "groups": [
        LOGBOOK_SETTINGS_GROUP,
    ],
}

UPDATE_PAGE = {
    "title": _("Update"),
    "icon": "view-refresh-symbolic",
    "groups": [
        UPDATE_SETTINGS_GROUP,
    ],
}

# --- Combined Structure ---

PREFERENCES_STRUCTURE = [
    RADAR_PAGE,
    LOGBOOK_PAGE,
    UPDATE_PAGE,
]

