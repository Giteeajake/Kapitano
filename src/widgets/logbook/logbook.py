from gi.repository import Gtk, Adw
from .i18n import _
from .base_status_page import BaseStatusPage
from .conditional_stack import ConditionalStack
from .logbook_store import get_logbook_entries


class Logbook(Gtk.Box):
    def __init__(self):
        super().__init__(orientation=Gtk.Orientation.VERTICAL)
        self.set_hexpand(True)
        self.set_vexpand(True)

        self.stack = ConditionalStack()

        self.__create_list_view()
        self.__create_empty_status()

        self.stack.add_view("log", self.scroll)
        self.stack.add_view("empty", self.empty_status)

        self.append(self.stack)

        self.__load_entries()

    def __create_list_view(self):
        self.scroll = Gtk.ScrolledWindow()
        self.scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        self.scroll.set_hexpand(True)
        self.scroll.set_vexpand(True)

        self.container = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        self.container.set_margin_top(12)
        self.container.set_margin_bottom(12)
        self.container.set_margin_start(12)
        self.container.set_margin_end(12)
        self.container.set_halign(Gtk.Align.CENTER)

        self.listbox = Gtk.ListBox()
        self.listbox.add_css_class("boxed-list")
        self.listbox.set_selection_mode(Gtk.SelectionMode.NONE)

        self.container.append(self.listbox)
        self.scroll.set_child(self.container)

    def __create_empty_status(self):
        self.empty_status = BaseStatusPage()
        self.empty_status.set_status(
            _("All Clear"),
            _("No hostiles logged during operation."),
            "weather-clear-symbolic",
        )

    def __load_entries(self):
        self.listbox.remove_all()
        entries = get_logbook_entries()

        if not entries:
            self.stack.set_state("empty")
            return

        for entry in entries:
            timestamp = entry["timestamp"]
            detected_count = entry["detected_count"]

            date_label = timestamp.strftime("%Y-%m-%d %H:%M:%S")

            row = Adw.ActionRow(title=date_label, activatable=False)
            row.add_css_class("boxed-list-row")

            suffix_text = (
                _("{count} threat").format(count=detected_count)
                if detected_count == 1
                else _("{count} threats").format(count=detected_count)
            )
            suffix_label = Gtk.Label(label=suffix_text)
            suffix_label.set_margin_start(20)
            suffix_label.set_halign(Gtk.Align.END)
            suffix_label.add_css_class("dim-label")

            row.add_suffix(suffix_label)
            self.listbox.append(row)

        self.stack.set_state("log")
