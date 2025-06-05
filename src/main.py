import sys
import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Gtk, Gio, Adw
from .window import Window
from .app_config import APPLICATION_ID
from .paths_config import BASE_RESOURCE_PATH
from .app_actions import ALL_APP_ACTIONS, DEFAULT_SHORTCUTS


class MainApplication(Adw.Application):
    def __init__(self):
        super().__init__(
            application_id=APPLICATION_ID,
            flags=Gio.ApplicationFlags.DEFAULT_FLAGS,
            resource_base_path=BASE_RESOURCE_PATH,
        )
        self.__register_app_actions()

    def do_activate(self):
        win = self.props.active_window
        if not win:
            win = Window(application=self)
        win.present()

    def __create_action(self, name, callback, shortcuts=None):
        action = Gio.SimpleAction.new(name, None)
        action.connect("activate", callback)
        self.add_action(action)
        if shortcuts:
            self.set_accels_for_action(f"app.{name}", shortcuts)

    def __register_app_actions(self):
        for name, handler in ALL_APP_ACTIONS.items():
            self.__create_action(
                name,
                lambda action, param=None, h=handler: h(self),
                shortcuts=DEFAULT_SHORTCUTS.get(name, []),
            )


def main(version):
    app = MainApplication()
    return app.run(sys.argv)
