import math
import random
import datetime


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

    def draw(self, cr, now, is_dark, x, y):
        pulse = 0.15 * math.sin(now * self.speed + self.phase)
        brightness = min(1.0, max(0.1, self.base_brightness + pulse))

        dx = 0.5 * math.sin(now * self.speed) * self.depth
        dy = 0.5 * math.cos(now * self.speed) * self.depth
        x += dx
        y += dy

        if is_dark:
            r, g, b = 1.0, 1.0 - self.hue, 1.0
        else:
            r, g, b = 0.0, self.hue, 0.0

        glow = self.size * 3.5 * self.depth
        cr.set_source_rgba(r, g, b, brightness * 0.08)
        cr.arc(x, y, glow, 0, 2 * math.pi)
        cr.fill()

        cr.set_source_rgba(r, g, b, brightness)
        cr.arc(x, y, self.size, 0, 2 * math.pi)
        cr.fill()


class Constellation:
    def __init__(
        self, name, stars, stars_indices, line_color=(1, 1, 1, 0.4), line_width=1.0
    ):
        self.name = name
        self.stars = stars
        self.stars_indices = stars_indices
        self.line_color = line_color
        self.line_width = line_width

    def draw_lines(self, cr, now, star_objects, width, height):
        cr.set_source_rgba(*self.line_color)
        cr.set_line_width(self.line_width)

        # Use positions from star_objects, which are already offset normalized positions
        xs = [star_objects[i].x for i in range(len(self.stars))]
        ys = [star_objects[i].y for i in range(len(self.stars))]

        center_x = sum(xs) / len(xs) if xs else 0.5
        center_y = sum(ys) / len(ys) if ys else 0.5

        # Offset to move center near middle (0.5, 0.5)
        offset_x = 0.5 - center_x
        offset_y = 0.5 - center_y

        for i1, i2 in self.stars_indices:
            if i1 >= len(star_objects) or i2 >= len(star_objects):
                continue

            # Positions from star objects
            x1 = star_objects[i1].x + offset_x
            y1 = star_objects[i1].y + offset_y
            x2 = star_objects[i2].x + offset_x
            y2 = star_objects[i2].y + offset_y

            cr.move_to(x1 * width, y1 * height)
            cr.line_to(x2 * width, y2 * height)
            cr.stroke()


def get_seed_for_date(date=datetime.date.today()):
    return date.year * 10000 + date.month * 100 + date.day


random.seed(get_seed_for_date())


def generate_star_cluster(count=7):
    # Broader spread to mix better with background stars
    cx, cy = random.uniform(0.3, 0.7), random.uniform(0.3, 0.7)
    spread = 0.25  # Less tight than 0.4, more believable
    return [
        (
            min(max(cx + random.uniform(-spread, spread), 0), 1),
            min(max(cy + random.uniform(-spread, spread), 0), 1),
        )
        for _ in range(count)
    ]


def build_constellation_connections(
    stars, max_connections=2, max_extra_edges=3, max_distance=0.35
):
    parent = list(range(len(stars)))

    def find(u):
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        return u

    def union(u, v):
        pu, pv = find(u), find(v)
        if pu == pv:
            return False
        parent[pu] = pv
        return True

    edges = [
        (math.hypot(x2 - x1, y2 - y1), i, j)
        for i, (x1, y1) in enumerate(stars)
        for j, (x2, y2) in enumerate(stars)
        if i < j
    ]

    edges.sort()
    connections = []
    degree = [0] * len(stars)  # Track connections per star

    # First build MST
    for dist, i, j in edges:
        if union(i, j):
            connections.append((i, j))
            degree[i] += 1
            degree[j] += 1

    # Then add extra edges sparingly
    extra_edges_added = 0
    for dist, i, j in edges:
        if extra_edges_added >= max_extra_edges:
            break
        if (i, j) in connections or (j, i) in connections:
            continue
        if dist > max_distance:
            continue
        if degree[i] >= max_connections or degree[j] >= max_connections:
            continue
        # Optional: add a randomness filter to avoid mechanical patterns
        if random.random() < 0.4:
            connections.append((i, j))
            degree[i] += 1
            degree[j] += 1
            extra_edges_added += 1

    return connections


def generate_daily_constellation(name="Asterion", count=7):
    stars = generate_star_cluster(count)
    indices = build_constellation_connections(stars)
    return Constellation(
        name=name,
        stars=stars,
        stars_indices=indices,
        line_color=(1.0, 0.9, 0.6, 0.5),
        line_width=1.5,
    )


def generate_starfield(total_count, constellation=None):
    num_constellation_stars = len(constellation.stars) if constellation else 0
    num_background_stars = total_count - num_constellation_stars

    constellation_offset_x = 0
    constellation_offset_y = 0

    if constellation:
        xs = [pos[0] for pos in constellation.stars]
        ys = [pos[1] for pos in constellation.stars]
        center_x = sum(xs) / len(xs)
        center_y = sum(ys) / len(ys)
        constellation_offset_x = 0.5 - center_x
        constellation_offset_y = 0.5 - center_y

    background_stars = [
        Star(
            x=random.uniform(0, 1),
            y=random.uniform(0, 1),
            size=random.uniform(0.8, 2.5),
            base_brightness=random.uniform(0.5, 1.0),
            hue=random.uniform(0.0, 0.2),
            speed=random.uniform(0.05, 0.3),
            depth=random.uniform(0.3, 1.0),
        )
        for _ in range(num_background_stars)
    ]

    constellation_stars = []
    if constellation:
        for nx, ny in constellation.stars:
            # Apply offset here
            x = min(max(nx + constellation_offset_x, 0), 1)
            y = min(max(ny + constellation_offset_y, 0), 1)

            constellation_stars.append(
                Star(
                    x=x,
                    y=y,
                    size=random.uniform(1.2, 2.8),
                    base_brightness=1.0,
                    hue=random.uniform(0.05, 0.15),
                    speed=random.uniform(0.05, 0.15),
                    depth=1.0,
                )
            )

    return constellation_stars + background_stars
