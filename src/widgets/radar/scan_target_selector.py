from gi.repository import Gtk, GLib, GObject, Adw
from .clamav import scan, extract_infections_from_scan_result

class ScanTargetSelector(Gtk.Box):
    __gsignals__ = {
        'scan-start': (GObject.SIGNAL_RUN_FIRST, None, ()),
        'scan-finish': (GObject.SIGNAL_RUN_FIRST, None, (bool, bool, object)),
    }

    def __init__(self, parent_window):
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        self.parent_window = parent_window

        self.page = Adw.StatusPage()
        self.page.set_valign(Gtk.Align.FILL)
        self.page.set_halign(Gtk.Align.FILL)
        self.page.set_hexpand(True)
        self.page.set_vexpand(True)
        self.append(self.page)

        self.page.set_title(_("Awaiting Orders"))
        self.page.set_description(_("Designate targets to initiate scan."))
        self.page.set_icon_name("object-select-symbolic")

        # Buttons
        self.select_files_button = Gtk.Button(label=_("Select Files"))
        self.select_folders_button = Gtk.Button(label=_("Select Folders"))

        self.select_files_button.connect(
            "clicked", lambda btn: self.open_selector(target_type="files")
        )
        self.select_folders_button.connect(
            "clicked", lambda btn: self.open_selector(target_type="folders")
        )

        for btn in (self.select_files_button, self.select_folders_button):
            btn.add_css_class("pill")
            btn.add_css_class("suggested-action")
            btn.set_valign(Gtk.Align.CENTER)
            btn.set_halign(Gtk.Align.CENTER)

        # Container for action buttons
        self.button_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        self.button_box.set_halign(Gtk.Align.CENTER)
        self.page.set_child(self.button_box)

        # Add buttons to the button box
        self.button_box.append(self.select_files_button)
        self.button_box.append(self.select_folders_button)

    def open_selector(self, target_type: str):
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
                        lambda scan_success, message: self.assess_infection_risk(scan_success, message),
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

    def assess_infection_risk(self, scan_success: bool, message: str):
        infections = []

        if scan_success:
            infections = extract_infections_from_scan_result(message)

        is_safe = not bool(infections)
        self.emit('scan-finish', scan_success, is_safe, infections)

