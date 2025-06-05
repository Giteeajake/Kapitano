from .about_dialog import show_about_dialog


def on_quit_action(app, *args):
    app.quit()


def on_about_action(app, *args):
    show_about_dialog(app.props.active_window)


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
