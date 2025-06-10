from gi.repository import Gtk
from .i18n import _
from .app_config import APP, TRANSLATE_CREDITS_URL
from .paths_config import USER_DATA_DIR

from .study_timer import StudyTimer

APP_NAME = _(APP)
APP_SUMMARY = _("Let your study light the stars")
APP_TRANSLATOR_CREDITS = _("Community Contributors") + TRANSLATE_CREDITS_URL

MENU_TOOLTIP_TEXT = _("Main Menu")
MENU_ITEMS = [
    (_("Preferences"), "app.preferences"),
    (_("Keyboard Shortcuts"), "win.show-help-overlay"),
    (_("About Kapitano"), "app.about"),
]

tab1 = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
tab1.append(StudyTimer())

tab2 = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
tab2.append(Gtk.Label(label=_(USER_DATA_DIR)))

tab3 = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
tab3.append(Gtk.Label(label=_("This is another tab.")))

TABS = [
    (_("Study Timer"), "study", "media-playback-start-symbolic", tab1),
    (_("Log & Stats"), "log", "view-statistics-symbolic", tab2),
    (_("More"), "more", "help-about-symbolic", tab3),
]
