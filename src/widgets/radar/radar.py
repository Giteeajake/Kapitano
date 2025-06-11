from gi.repository import Gtk, GLib
from .conditional_stack import ConditionalStack
from .progress_page import ProgressPage
from .scan_target_selector import ScanTargetSelector
from .scan_result_page import ScanResultPage
from .clamav import get_clamav_version, is_ready_to_scan


class Radar(Gtk.Box):
    def __init__(self, window):
        super().__init__(orientation=Gtk.Orientation.VERTICAL)
        self.set_hexpand(True)
        self.set_vexpand(True)

        self.__last_infections = None

        self.stack = ConditionalStack()

        # Create and add views
        self.scan_target_selector = ScanTargetSelector(window)
        self.scan_target_selector.connect("scan-start", self.__on_scan_start)
        self.scan_target_selector.connect("scan-finish", self.__on_scan_finish)

        self.progress_page = ProgressPage()

        self.scan_result_page = ScanResultPage()
        self.scan_result_page.connect_scan_another(self.__on_radar_ping)
        self.scan_result_page.connect_check_infection(
            self.__on_scan_finish_check_infection
        )
        self.scan_result_page.connect_recheck_readiness(self.__on_recheck_readiness)

        self.stack.add_view("scan_target_selector", self.scan_target_selector)
        self.stack.add_view("progress_page", self.progress_page)
        self.stack.add_view("scan_result_page", self.scan_result_page)

        self.append(self.stack)

        GLib.idle_add(self.__load_clamav_version_info)

    def __on_version_info_ready(self, version_info: dict):
        if is_ready_to_scan(version_info):
            self.stack.set_state("scan_target_selector")
        else:
            self.scan_result_page.set_condition(scan_possible=False)
            self.stack.set_state("scan_result_page")

    def __load_clamav_version_info(self):
        get_clamav_version(self.__on_version_info_ready)
        return False  # only run once

    def __on_recheck_readiness(self, widget):
        # Prevent repeated rapid clicks
        self.stack.set_state("progress_page")
        GLib.timeout_add_seconds(1, self.__load_clamav_version_info)

    def __on_radar_ping(self, widget):
        self.stack.set_state("scan_target_selector")

    def __on_scan_start(self, widget):
        self.stack.set_state("progress_page")

    def __on_scan_finish(
        self, widget, scan_success: bool, is_safe: bool, infections: list
    ):
        self.__last_infections = infections
        self.scan_result_page.set_condition(
            scan_possible=True, scan_success=scan_success, is_safe=is_safe
        )
        self.stack.set_state("scan_result_page")

    def __on_scan_finish_check_infection(self, widget):
        if self.__last_infections:
            print(self.__last_infections)
