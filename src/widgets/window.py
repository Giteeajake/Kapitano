from gi.repository import Adw, Gtk, Gio
from .i18n import _
from .paths_config import WINDOW_RESOURCE_PATH, USER_DATA_DIR
from .ui_config import APP_NAME, MENU_TOOLTIP_TEXT, MENU_ITEMS

from .radar import Radar
from .logbook import Logbook
from .update import Update


@Gtk.Template(resource_path=WINDOW_RESOURCE_PATH)
class Window(Adw.ApplicationWindow):
    __gtype_name__ = "Window"

    toolbar_view: Adw.ToolbarView = Gtk.Template.Child()

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.application = self.get_application()

        self.__setup_title()
        self.__setup_view_stack()
        self.__setup_view_switcher()
        self.__setup_menu_button()
        self.__setup_header_bar()
        self.__setup_toolbar_view()
        self.__add_menu_items()
        self.__add_radar_tab()
        self.__add_logbook_tab()
        self.__add_update_tab()

        self.__add_test_tab()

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

    def __add_radar_tab(self):
        self.radar = Radar(application=self.application, window=self)
        self.radar.connect("hostile-contact", self.__on_hostile_contact)
        self.view_stack.add_titled(self.radar, "radar", _("Radar"))
        self.view_stack.get_page(self.radar).set_icon_name("find-location-symbolic")

    def __add_logbook_tab(self):
        self.logbook = Logbook(application=self.application)
        self.view_stack.add_titled(self.logbook, "logbook", _("Logbook"))
        self.view_stack.get_page(self.logbook).set_icon_name(
            "x-office-calendar-symbolic"
        )

    def __add_update_tab(self):
        self.update = Update()
        self.view_stack.add_titled(self.update, "update", _("Update"))
        self.view_stack.get_page(self.update).set_icon_name("view-refresh-symbolic")

    def __on_hostile_contact(self, widget):
        self.logbook.reload()

    def __add_test_tab(self):

        from .preferences_store import (
            list_preferences_keys,
            get_preference_int,
            set_preference_int,
            delete_preference,
        )

        set_preference_int("languages", "old", 6783924794287549090803)
        # delete_preference("languages", "old")
        label = get_preference_int("languages", "old")
        # label = "a"

        self.test = Gtk.Label(label=label)
        self.view_stack.add_titled(self.test, "test", _("test"))
