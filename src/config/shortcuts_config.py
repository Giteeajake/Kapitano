from .i18n import _

SHORTCUT_TITLES = {
    "quit": _("Quit"),
    "preferences": _("Preferences"),
    "about": _("About"),
    "shortcuts": _("Show Shortcuts"),
}

SHORTCUTS = {
    _("General"): {
        "quit": ["<primary>q"],
        "about": ["F1"],
        "preferences": ["<primary>comma"],
        "shortcuts": ["<primary>slash"],
    },
}
