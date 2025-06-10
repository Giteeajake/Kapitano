from gi.repository import Adw, Gtk, Gio
from .constellation_view import ConstellationView
from .paths_config import WINDOW_RESOURCE_PATH, USER_DATA_DIR
from .ui_config import APP_NAME, MENU_TOOLTIP_TEXT, MENU_ITEMS

from .study_timer import StudyTimer
from .target_selector import TargetSelector
from .scan_progress_page import ScanProgressPage


@Gtk.Template(resource_path=WINDOW_RESOURCE_PATH)
class Window(Adw.ApplicationWindow):
    __gtype_name__ = "Window"

    toolbar_view: Adw.ToolbarView = Gtk.Template.Child()

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.__setup_title()
        self.__setup_view_stack()
        self.__setup_view_switcher()
        self.__setup_menu_button()
        self.__setup_header_bar()
        self.__setup_toolbar_view()
        self.__add_menu_items()
        self.__add_tabs()

    # === UI Setup Methods ===

    def __setup_title(self):
        self.set_title(APP_NAME)

    def __setup_view_stack(self):
        self.view_stack = Adw.ViewStack()

    def __setup_view_switcher(self):
        self.view_switcher = Adw.ViewSwitcher()
        self.view_switcher.set_policy(Adw.ViewSwitcherPolicy.WIDE)
        self.view_switcher.set_stack(self.view_stack)

    def __setup_menu_button(self):
        self.menu_section = Gio.Menu()
        self.menu_model = Gio.Menu()
        self.menu_model.append_section(None, self.menu_section)

        self.menu_button = Gtk.MenuButton.new()
        self.menu_button.set_tooltip_text(MENU_TOOLTIP_TEXT)
        self.menu_button.set_icon_name("open-menu-symbolic")
        self.menu_button.set_property("primary", True)
        self.menu_button.set_menu_model(self.menu_model)

    def __setup_header_bar(self):
        self.header_bar = Adw.HeaderBar()
        self.header_bar.set_title_widget(self.view_switcher)
        self.header_bar.pack_end(self.menu_button)

    def __setup_toolbar_view(self):
        self.toolbar_view.add_top_bar(self.header_bar)
        self.toolbar_view.set_content(self.view_stack)

    # === Menu & Tabs ===

    def __add_menu_items(self):
        for name, action in MENU_ITEMS:
            self.menu_section.append(name, action)

    def __add_tabs(self):
        # Create the Study Timer tab
        tab1 = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        tab1.append(StudyTimer())

        # Create the Log & Stats tab
        tab2 = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        tab2.append(Gtk.Label(label=_(USER_DATA_DIR)))

        # Create the scanner tab
        self.scanner_view = Gtk.Stack()

        target_selector = TargetSelector(self)
        target_selector.connect('scan-start', self.__on_scan_start)
        target_selector.connect('scan-finish', self.__on_scan_finish)

        self.scanner_view.add_named(target_selector, "target_selector")
        self.scanner_view.add_named(ScanProgressPage(), "scan_progress_page")

        self.scanner_view.set_visible_child_name("target_selector")

        # Add tabs to the view stack
        self.view_stack.add_titled(tab1, "study", _("Study Timer"))
        self.view_stack.add_titled(tab2, "log", _("Log & Stats"))
        self.view_stack.add_titled(self.scanner_view, "scanner_view", _("scanner_view"))

        # Set icons for the tabs
        self.view_stack.get_page(tab1).set_icon_name("media-playback-start-symbolic")
        self.view_stack.get_page(tab2).set_icon_name("view-statistics-symbolic")
        self.view_stack.get_page(self.scanner_view).set_icon_name("help-about-symbolic")

    # === Malware Scanner ===

    def __on_scan_start(self, widget):
        self.scanner_view.set_visible_child_name("scan_progress_page")

    def __on_scan_finish(self, widget, success, message):
        self.scanner_view.set_visible_child_name("target_selector")

        print(f"Scan finished: success={success}, message={message}")
