from gi.repository import Gtk, GLib
from .clamav import scan


class TargetSelector(Gtk.Box):
    def __init__(self, parent_window):
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.parent_window = parent_window

        self.button_select_files = Gtk.Button(label="Select files")
        self.button_select_folders = Gtk.Button(label="Select folders")

        self.button_select_files.connect(
            "clicked", lambda btn: self.open_dialog(target_type="files")
        )
        self.button_select_folders.connect(
            "clicked", lambda btn: self.open_dialog(target_type="folders")
        )

        self.append(self.button_select_files)
        self.append(self.button_select_folders)

    def open_dialog(self, target_type):
        def on_selection_complete(dialog, result):
            try:
                if target_type == "files":
                    targets = dialog.open_multiple_finish(result)
                elif target_type == "folders":
                    targets = dialog.select_multiple_folders_finish(result)
                else:
                    targets = []

                if targets:
                    scan_paths = [target.get_path() for target in targets]

                    scan(
                        scan_paths,
                        lambda success, message: self._on_command_result(success, message),
                    )
            except GLib.Error as e:
                self._append_to_log(f"Selection error: {e.message}")

        dialog = Gtk.FileDialog()

        if target_type == "files":
            dialog.open_multiple(
                self.parent_window, None, on_selection_complete
            )
        elif target_type == "folders":
            dialog.select_multiple_folders(
                self.parent_window, None, on_selection_complete
            )

    def _on_command_result(self, success, message):
        prefix = "✅" if success else "❌"
        self._append_to_log(f"{prefix} {message}")

    def _append_to_log(self, message):
        print(message)
