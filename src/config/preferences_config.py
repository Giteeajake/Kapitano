from .i18n import _

# --- Groups ---

RADAR_BEHAVIOR_GROUP = {
    "title": _("Behavior"),
    "rows": [
        {
            "key": "radar.notify_on_scan_end",
            "title": _("Show notification when scan ends"),
            "suffix_type": "switch",
        },
    ],
}


RADAR_SCAN_OPTIONS_GROUP = {
    "title": _("Scan Options"),
    "rows": [
        {
            "key": "clamscan.recursive",
            "title": _("Scan directories recursively"),
            "suffix_type": "switch",
        },
        {
            "key": "clamscan.detect_pua",
            "title": _("Detect potentially unwanted applications"),
            "suffix_type": "switch",
        },
        {
            "key": "clamscan.detect_structured",
            "title": _("Detect sensitive data"),
            "subtitle": _("Social Security Numbers and credit card details"),
            "suffix_type": "switch",
        },
        {
            "key": "clamscan.heuristic_alerts",
            "title": _("Enable heuristic alerting"),
            "suffix_type": "switch",
        },
    ],
}

LOGBOOK_SETTINGS_GROUP = {
    "rows": [
        {
            "key": "logbook.delete_on_exit",
            "title": _("Delete logs automatically on exit"),
            "suffix_type": "switch",
        },
        {
            "title": _("Clear all logs now"),
            "suffix_type": "action",
        },
    ],
}

UPDATE_SETTINGS_GROUP = {
    "rows": [
        {
            "key": "freshclam.auto_update_on_start",
            "title": _("Update malware database at startup"),
            "suffix_type": "switch",
        },
    ],
}


# --- Pages ---

RADAR_PAGE = {
    "title": _("Radar"),
    "icon": "find-location-symbolic",
    "groups": [
        RADAR_BEHAVIOR_GROUP,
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

