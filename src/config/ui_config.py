from gi.repository import Gtk
from .i18n import _
from .app_config import APP, TRANSLATE_CREDITS_URL

APP_NAME = _(APP)
APP_SUMMARY = _("Stay safe from malware")
APP_TRANSLATOR_CREDITS = _("Community Contributors") + TRANSLATE_CREDITS_URL

MENU_TOOLTIP_TEXT = _("Main Menu")
MENU_ITEMS = [
    (_("Preferences"), "app.preferences"),
    (_("Keyboard Shortcuts"), "app.shortcuts"),
    (_("About Kapitano"), "app.about"),
]
