import time
from gi.repository import Gtk, GLib
from .sky import generate_daily_constellation, generate_starfield


class ConstellationView(Gtk.DrawingArea):
    __gtype_name__ = "ConstellationView"

    def __init__(self):
        super().__init__()
        self.set_hexpand(True)
        self.set_vexpand(True)

        self.show_constellation_lines = True
        self.constellations = []
        self.start_time = time.time()

        self.set_draw_func(self.draw_sky)

        constellation = generate_daily_constellation()
        self.constellations.append(constellation)
        self.stars = generate_starfield(total_count=100, constellation=constellation)

        GLib.timeout_add(16, self.animate)

    def animate(self):
        self.queue_draw()
        return True

    def on_realize(self, widget):
        self.generate_stars()

    def set_stars(self, stars):
        self.stars = stars
        self.queue_draw()

    def add_constellation(self, constellation):
        self.constellations.append(constellation)
        self.queue_draw()

    def clear_constellations(self):
        self.constellations.clear()
        self.queue_draw()

    def toggle_constellation_lines(self, enabled=None):
        if enabled is None:
            self.show_constellation_lines = not self.show_constellation_lines
        else:
            self.show_constellation_lines = bool(enabled)
        self.queue_draw()

    def generate_stars(self, count=100):
        width = self.last_width or 500
        height = self.last_height or 500

        constellation = self.constellations[0] if self.constellations else None
        self.stars = generate_starfield(width, height, count, constellation)
        self.queue_draw()

    def draw_sky(self, area, cr, width, height):
        settings = self.get_settings()
        is_dark = settings.get_property("gtk-application-prefer-dark-theme")
        now = time.time() - self.start_time

        for star in self.stars:
            scaled_x = star.x * width
            scaled_y = star.y * height
            star.draw(cr, now, is_dark, scaled_x, scaled_y)

        if self.show_constellation_lines:
            for constellation in self.constellations:
                constellation.draw_lines(cr, now, self.stars, width, height)
