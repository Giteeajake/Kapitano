from gi.repository import Gtk
from .i18n import _
from .app_config import APP, TRANSLATE_CREDITS_URL
from .constellation_view import Constellation, ConstellationView

APP_NAME = _(APP)
APP_SUMMARY = _("Let your study light the stars")
APP_TRANSLATOR_CREDITS = _("Community Contributors") + TRANSLATE_CREDITS_URL

MENU_TOOLTIP_TEXT = _("Main Menu")
MENU_ITEMS = [
    (_("Preferences"), "app.preferences"),
    (_("Keyboard Shortcuts"), "win.show-help-overlay"),
    (_("About Stelaro"), "app.about"),
]


# TEST START


# Create the widget
view = ConstellationView()

# Define a constellation: connect star indices (e.g. star 0 to 5, 5 to 10)
ursa_major_stars = [
    (0.10, 0.50),  # Dubhe
    (0.20, 0.60),  # Merak
    (0.30, 0.55),  # Phecda
    (0.40, 0.50),  # Megrez
    (0.55, 0.52),  # Alioth
    (0.70, 0.55),  # Mizar
    (0.85, 0.60),  # Alkaid
    (0.05, 0.70),  # Near Dubhe (Bear body extension)
    (0.15, 0.80),  # Lower back
    (0.25, 0.85),  # Lower belly
    (0.35, 0.80),  # Hind leg
    (0.60, 0.75),  # Front shoulder
    (0.75, 0.80),  # Front leg
    (0.90, 0.75),  # Paw
]


ursa_major_indices = [
    (0, 1),
    (1, 2),
    (2, 3),  # Back of the Dipper
    (3, 4),
    (4, 5),
    (5, 6),  # Handle
    (0, 7),
    (7, 8),
    (8, 9),
    (9, 10),  # Bear’s hind side
    (4, 11),
    (11, 12),
    (12, 13),  # Bear’s front paw
]

ursa_major = Constellation(
    name="Ursa Major",
    stars=ursa_major_stars,
    stars_indices=ursa_major_indices,
    line_color=(0.6, 0.8, 1.0, 0.6),  # Pale blue-white
    line_width=1.3,
)

# Add constellation
view.add_constellation(ursa_major)

# You can toggle lines on/off
view.toggle_constellation_lines(True)  # or False


# TEST END

tab1 = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
tab1.append(view)

tab2 = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
tab2.append(Gtk.Label(label=_("This is the Log & Stats tab.")))

tab3 = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
tab3.append(Gtk.Label(label=_("This is another tab.")))

TABS = [
    (_("Study Timer"), "study", "media-playback-start-symbolic", tab1),
    (_("Log & Stats"), "log", "view-statistics-symbolic", tab2),
    (_("More"), "more", "help-about-symbolic", tab3),
]
