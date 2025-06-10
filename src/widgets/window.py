from gi.repository import Adw, Gtk, Gio
from .constellation_view import ConstellationView
from .paths_config import WINDOW_RESOURCE_PATH, USER_DATA_DIR
from .ui_config import APP_NAME, MENU_TOOLTIP_TEXT, MENU_ITEMS

from .study_timer import StudyTimer
from .scan_target_selector import ScanTargetSelector
from .scan_progress_page import ScanProgressPage
from .scan_result_page import ScanResultPage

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
        self.__add_radar_tab()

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

    def __add_menu_items(self):
        for name, action in MENU_ITEMS:
            self.menu_section.append(name, action)

    # === Radar ===

    def __add_radar_tab(self):
        self.radar = Gtk.Stack()

        scan_target_selector = ScanTargetSelector(self)
        scan_target_selector.connect('scan-start', self.__on_scan_start)
        scan_target_selector.connect('scan-finish', self.__on_scan_finish)

        scan_progress_page = ScanProgressPage()

        self.scan_result_page = ScanResultPage()
        self.scan_result_page.connect_scan_another(self.__on_radar_ping)
        self.scan_result_page.connect_check_infection(self.__on_scan_finish_check_infection)

        self.radar.add_named(scan_target_selector, "scan_target_selector")
        self.radar.add_named(scan_progress_page, "scan_progress_page")
        self.radar.add_named(self.scan_result_page, "scan_result_page")

        self.__set_radar_to_target_selector()

        # Add to the view stack
        self.view_stack.add_titled(self.radar, "radar", _("Radar"))
        self.view_stack.get_page(self.radar).set_icon_name("find-location-symbolic")

    def __set_radar_to_target_selector(self):
        self.radar.set_visible_child_name("scan_target_selector")

    def __on_radar_ping(self, widget):
        self.__set_radar_to_target_selector()

    def __on_scan_start(self, widget):
        self.radar.set_visible_child_name("scan_progress_page")

    def __on_scan_finish(self, widget, scan_success: bool, is_safe: bool, infections: list):
        self.__last_infections = infections
        self.scan_result_page.set_condition(scan_success, is_safe)
        self.radar.set_visible_child_name("scan_result_page")

    def __on_scan_finish_check_infection(self, widget):
        if self.__last_infections:
            print(self.__last_infections)

