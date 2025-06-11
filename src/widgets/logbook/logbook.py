from gi.repository import Adw
from .i18n import _
from .base_list_view import BaseListView
from .logbook_entry_dialog import LogbookEntryDialog
from .logbook_store import get_logbook_entries


class Logbook(BaseListView):
    def __init__(self, application):
        super().__init__()
        self.application = application
        self.set_empty_status(
            _("All Clear"),
            _("No hostiles logged during operation."),
            "weather-clear-symbolic",
        )
        self.connect("row-activated", self.on_row_activated)
        self.__load_entries()

    def __load_entries(self):
        self.clear()
        entries = get_logbook_entries()

        if not entries:
            self.show_empty()
            return

        for entry in entries:
            title = entry["timestamp"]
            subtitle = _("{n} hostile(s)").format(n=entry["hostile_count"])
            row = Adw.ActionRow(title=title, subtitle=subtitle)
            row.set_activatable(True)
            row.set_selectable(True)
            row.entry = entry
            self.add_row(row)

        self.show_list()

    def on_row_activated(self, widget, row):
        entry = getattr(row, "entry", None)
        if entry:
            dialog = LogbookEntryDialog(self.application, entry)
            dialog.present()

