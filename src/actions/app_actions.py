from gi.repository import Adw
from .i18n import _


def on_quit_action(app, *args):
    app.quit()


def on_about_action(app, *args):
    about = Adw.AboutDialog(
        application_name="stelaro",
        application_icon="page.codeberg.zynequ.Stelaro",
        developer_name="xyra",
        version="0.1.0",
        developers=["xyra"],
        copyright="© 2025 xyra",
    )
    about.set_translator_credits(_("translator-credits"))
    about.present(app.props.active_window)


def on_preferences_action(app, *args):
    print("app.preferences action activated")


ALL_APP_ACTIONS = {
    "quit": on_quit_action,
    "about": on_about_action,
    "preferences": on_preferences_action,
}

DEFAULT_SHORTCUTS = {
    "quit": ["<primary>q"],
}
