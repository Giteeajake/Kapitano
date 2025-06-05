from .i18n import _
from .app_config import APP, TRANSLATE_CREDITS_URL

APP_NAME = _(APP)

APP_SUMMARY = _("Let your study light the stars")

APP_TRANSLATOR_CREDITS = _("Community Contributors") + TRANSLATE_CREDITS_URL

MENU_TOOLTIP_TEXT = _("Main Menu")

MENU_ITEMS = [
    (_("Preferences"), "app.preferences"),
    (_("Keyboard Shortcuts"), "win.show-help-overlay"),
    (_("About Stelaro"), "app.about"),
]

TABS = [
    (_("Welcome to Tab 1"), "tab1", "preferences-system-symbolic"),
    (_("Welcome to Tab 2"), "tab2", "keyboard-shortcuts-symbolic"),
    (_("Welcome to Tab 3"), "tab3", "help-about-symbolic"),
]
