from gi.repository import Gtk, GLib, GObject, Adw
from .clamav import scan

class TargetSelector(Gtk.Box):
    __gsignals__ = {
        'scan-start': (GObject.SIGNAL_RUN_FIRST, None, ()),
        'scan-finish': (GObject.SIGNAL_RUN_FIRST, None, (bool, str)),
    }

    def __init__(self, parent_window):
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        self.parent_window = parent_window

        self.button_select_files = Gtk.Button(label="Select files")
        self.button_select_folders = Gtk.Button(label="Select folders")

        self.button_select_files.connect(
            "clicked", lambda btn: self.open_selector(target_type="files")
        )
        self.button_select_folders.connect(
            "clicked", lambda btn: self.open_selector(target_type="folders")
        )

        self.append(self.button_select_files)
        self.append(self.button_select_folders)

    def open_selector(self, target_type):
        def on_selection_complete(dialog, result):
            try:
                if target_type == "files":
                    targets = dialog.open_multiple_finish(result)
                elif target_type == "folders":
                    targets = dialog.select_multiple_folders_finish(result)
                else:
                    targets = []

                if targets:
                    self.emit('scan-start')

                    scan_paths = [target.get_path() for target in targets]
                    scan(
                        scan_paths,
                        lambda success, message: self.emit('scan-finish', success, message),
                    )
            except GLib.Error as e:
                # TODO: implement a toast message
                pass

        dialog = Gtk.FileDialog()

        if target_type == "files":
            dialog.open_multiple(
                self.parent_window, None, on_selection_complete
            )
        elif target_type == "folders":
            dialog.select_multiple_folders(
                self.parent_window, None, on_selection_complete
            )
