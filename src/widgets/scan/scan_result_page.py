from gi.repository import Gtk, GLib, Adw
from .i18n import _

class ScanResultPage(Gtk.Box):
    def __init__(self):
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=12)

        self.page = Adw.StatusPage()
        self.page.set_valign(Gtk.Align.FILL)
        self.page.set_halign(Gtk.Align.FILL)
        self.page.set_hexpand(True)
        self.page.set_vexpand(True)
        self.append(self.page)

        # Buttons
        self.scan_another_button = Gtk.Button(label=_("Scan Another"))
        self.scan_another_button.add_css_class("suggested-action")

        self.check_infection_button = Gtk.Button(label=_("Check Infection"))
        self.check_infection_button.add_css_class("destructive-action")

        for btn in (self.scan_another_button, self.check_infection_button):
            btn.add_css_class("pill")
            btn.set_valign(Gtk.Align.CENTER)
            btn.set_halign(Gtk.Align.CENTER)

        # Container for action buttons
        self.button_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        self.button_box.set_halign(Gtk.Align.CENTER)
        self.page.set_child(self.button_box)

    def __clear_action_buttons(self):
        child = self.button_box.get_first_child()
        while child is not None:
            next_child = child.get_next_sibling()
            self.button_box.remove(child)
            child = next_child

    def set_condition(self, scan_success: bool, is_safe: bool) -> None:
        self.__clear_action_buttons()
        self.button_box.append(self.scan_another_button)

        if scan_success:
            if is_safe:
                self.page.set_title(_("Condition Green"))
                self.page.set_description(_("All systems secure!"))
                self.page.set_icon_name("face-smile-big-symbolic")
            else:
                self.page.set_title(_("Hostile Contact"))
                self.page.set_description(_("Battle stations, prepare to engage!"))
                self.page.set_icon_name("face-devilish-symbolic")
                self.button_box.append(self.check_infection_button)
        else:
            self.page.set_title(_("Mission Abort"))
            self.page.set_description(_("Crew, report to action stations!"))
            self.page.set_icon_name("face-sad-symbolic")

    def connect_scan_another(self, callback):
        self.scan_another_button.connect("clicked", callback)

    def connect_check_infection(self, callback):
        self.check_infection_button.connect("clicked", callback)

