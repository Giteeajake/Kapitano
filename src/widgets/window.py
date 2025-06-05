from gi.repository import Adw, Gtk, Gio
from .paths_config import WINDOW_RESOURCE_PATH
from .ui_config import (
    APP_NAME,
    MENU_TOOLTIP_TEXT,
    MENU_ITEMS,
    TABS,
)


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
        for label, identifier, icon_name in TABS:
            self.__add_tab(label, identifier, icon_name)

    def __add_tab(self, label, identifier, icon_name):
        page = Gtk.Label(label=label)
        self.view_stack.add_titled(page, identifier, label)
        self.view_stack.get_page(page).set_icon_name(icon_name)
