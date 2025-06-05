import math
import random
import time
import datetime
from gi.repository import Gtk, GLib


class Star:
    def __init__(self, x, y, size, base_brightness, hue, speed, depth):
        self.x = x
        self.y = y
        self.size = size
        self.base_brightness = base_brightness
        self.hue = hue
        self.speed = speed
        self.depth = depth
        self.phase = random.uniform(0, 2 * math.pi)


class Constellation:
    def __init__(
        self, name, stars, stars_indices, line_color=(1, 1, 1, 0.4), line_width=1.0
    ):
        """
        stars: list of (x, y) in range [0, 1] for normalized positions
        stars_indices: list of (i1, i2) pairs for lines
        """
        self.name = name
        self.stars = stars
        self.stars_indices = stars_indices
        self.line_color = line_color
        self.line_width = line_width


class ConstellationView(Gtk.DrawingArea):
    def __init__(self):
        super().__init__()
        self.set_hexpand(True)
        self.set_vexpand(True)

        self.set_draw_func(self.draw_sky)

        self.star_positions = []
        self.constellations = []

        self.show_constellation_lines = True

        self.start_time = time.time()

        self.connect("realize", self.on_realize)
        GLib.timeout_add(16, self.animate)

    def on_realize(self, widget):
        self.generate_stars()

    def get_seed_for_date(self, date):
        return date.year * 10000 + date.month * 100 + date.day

    def set_stars(self, stars):
        """
        Replace star list entirely.
        `stars` is a list of Star instances.
        """
        self.star_positions = stars
        self.queue_draw()

    def add_constellation(self, constellation):
        """
        Add a Constellation instance.
        """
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
        today = datetime.date.today()
        seed = self.get_seed_for_date(today)
        random.seed(seed)

        alloc = self.get_allocation()
        width = alloc.width or 500
        height = alloc.height or 500

        # Assume one constellation for now
        constellation = self.constellations[0] if self.constellations else None
        num_constellation_stars = len(constellation.stars) if constellation else 0
        num_background_stars = count - num_constellation_stars

        # 1. Background stars
        background_stars = [
            Star(
                x=random.uniform(0, width),
                y=random.uniform(0, height),
                size=random.uniform(0.8, 2.5),
                base_brightness=random.uniform(0.5, 1.0),
                hue=random.uniform(0.0, 0.2),
                speed=random.uniform(0.05, 0.3),
                depth=random.uniform(0.3, 1.0),
            )
            for _ in range(num_background_stars)
        ]

        # 2. Constellation stars, mapped to center
        constellation_stars = []
        if constellation:
            center_x, center_y = width / 2, height / 2
            scale = min(width, height) * 0.25  # How much area constellation takes

            for nx, ny in constellation.stars:
                cx = center_x + (nx - 0.5) * scale
                cy = center_y + (ny - 0.5) * scale
                constellation_stars.append(
                    Star(
                        x=cx,
                        y=cy,
                        size=random.uniform(1.2, 2.8),
                        base_brightness=1.0,
                        hue=random.uniform(0.05, 0.15),
                        speed=random.uniform(0.05, 0.15),
                        depth=1.0,
                    )
                )

        self.star_positions = constellation_stars + background_stars

    def draw_sky(self, area, cr, width, height):
        settings = self.get_settings()
        is_dark = settings.get_property("gtk-application-prefer-dark-theme")

        # Do NOT draw background: let GTK handle it for theme compliance

        now = time.time() - self.start_time

        # Draw stars
        for star in self.star_positions:
            pulse = 0.15 * math.sin(now * star.speed + star.phase)
            brightness = min(1.0, max(0.1, star.base_brightness + pulse))

            dx = 0.5 * math.sin(now * star.speed) * star.depth
            dy = 0.5 * math.cos(now * star.speed) * star.depth
            x = star.x + dx
            y = star.y + dy

            if is_dark:
                r = 1.0
                g = 1.0 - star.hue
                b = 1.0
            else:
                r = 0.0
                g = star.hue
                b = 0.0

            glow_size = star.size * 3.5 * star.depth
            cr.set_source_rgba(r, g, b, brightness * 0.08)
            cr.arc(x, y, glow_size, 0, 2 * math.pi)
            cr.fill()

            cr.set_source_rgba(r, g, b, brightness)
            cr.arc(x, y, star.size, 0, 2 * math.pi)
            cr.fill()

        # Draw constellation lines if enabled
        if self.show_constellation_lines:
            for constellation in self.constellations:
                cr.set_source_rgba(*constellation.line_color)
                cr.set_line_width(constellation.line_width)

                for i1, i2 in constellation.stars_indices:
                    # Validate indices
                    if i1 >= len(self.star_positions) or i2 >= len(self.star_positions):
                        continue

                    s1 = self.star_positions[i1]
                    s2 = self.star_positions[i2]

                    # Calculate star positions with drift
                    dx1 = 0.5 * math.sin(now * s1.speed) * s1.depth
                    dy1 = 0.5 * math.cos(now * s1.speed) * s1.depth
                    x1, y1 = s1.x + dx1, s1.y + dy1

                    dx2 = 0.5 * math.sin(now * s2.speed) * s2.depth
                    dy2 = 0.5 * math.cos(now * s2.speed) * s2.depth
                    x2, y2 = s2.x + dx2, s2.y + dy2

                    cr.move_to(x1, y1)
                    cr.line_to(x2, y2)
                    cr.stroke()

    def animate(self):
        self.queue_draw()
        return True
