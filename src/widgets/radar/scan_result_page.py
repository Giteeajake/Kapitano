from gi.repository import Gtk
from .base_status_page import BaseStatusPage
from .i18n import _


class ScanResultPage(BaseStatusPage):
    def __init__(self):
        super().__init__()

        self.scan_another_button = Gtk.Button(label=_("Scan Another"))
        self.identify_threat_button = Gtk.Button(label=_("Identify Threat"))
        self.recheck_readiness_button = Gtk.Button(label=_("Recheck Readiness"))

    def set_condition(
        self,
        scan_possible: bool = False,
        scan_success: bool = False,
        is_safe: bool = False,
    ) -> None:
        self.clear_buttons()
        if scan_possible:
            self.add_button(self.scan_another_button, suggested=True)

            if scan_success:
                if is_safe:
                    self.set_status(
                        _("Condition Green"),
                        _("All systems secure!"),
                        "face-cool-symbolic",
                    )
                else:
                    self.add_button(self.identify_threat_button, destructive=True)
                    self.set_status(
                        _("Hostile Contact"),
                        _("Battle stations, prepare to engage!"),
                        "face-devilish-symbolic",
                    )
            else:
                self.set_status(
                    _("Mission Abort"),
                    _("Red alert! Damage control teams, report!"),
                    "computer-fail-symbolic",
                )
        else:
            self.add_button(self.recheck_readiness_button, suggested=True)
            self.set_status(
                _("Not Combat-Ready"),
                _("Update malware definitions before scanning."),
                "face-uncertain-symbolic",
            )

    def connect_scan_another(self, callback):
        self.scan_another_button.connect("clicked", callback)

    def connect_identify_threat(self, callback):
        self.identify_threat_button.connect("clicked", callback)

    def connect_recheck_readiness(self, callback):
        self.recheck_readiness_button.connect("clicked", callback)
