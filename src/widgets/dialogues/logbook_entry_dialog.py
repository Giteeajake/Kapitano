from gi.repository import Gtk, Adw


class ReportGroup(Adw.PreferencesGroup):
    def __init__(self, log_entry):
        super().__init__()

        def add_row(title, subtitle):
            row = Adw.ActionRow.new()
            row.set_title(title)
            row.set_subtitle(subtitle)
            self.add(row)

        add_row("Date", log_entry["timestamp"])
        add_row("Hostiles Detected", str(log_entry["hostile_count"]))
        add_row("Duration", log_entry.get("duration") or "Unknown")
        add_row("Engine", self.format_engine_info(log_entry))

    def format_engine_info(self, log_entry):
        parts = []
        for key in ["engine", "db_version", "db_date"]:
            value = log_entry.get(key)
            if value:
                parts.append(str(value))
        return "\n".join(parts) if parts else "Unknown"


class HostilesGroup(Adw.PreferencesGroup):
    def __init__(self, hostile_list):
        super().__init__()
        for hostile in hostile_list:
            row = Adw.ActionRow()
            row.set_title(hostile["signature"])
            row.set_subtitle(hostile["file"])
            row.set_activatable(True)
            self.add(row)


class HostilesPage(Adw.PreferencesPage):
    def __init__(self, hostile_list):
        super().__init__()
        self.set_title("Hostiles")
        self.set_icon_name("face-devilish-symbolic")
        self.add(HostilesGroup(hostile_list))


class ReportPage(Adw.PreferencesPage):
    def __init__(self, log_entry):
        super().__init__()
        self.set_title("Report")
        self.set_icon_name("x-office-presentation-symbolic")
        self.add(ReportGroup(log_entry))


class LogbookEntryDialog(Adw.PreferencesWindow):
    __gtype_name__ = "LogbookEntryDialog"

    def __init__(self, application, log_entry):
        super().__init__(application=application)
        self.set_search_enabled(False)

        hostile_list = log_entry.get("hostile_list")
        if hostile_list:
            self.add(HostilesPage(hostile_list))

        self.add(ReportPage(log_entry))
