from gi.repository import Gtk, Gdk, GLib


class StudyTimerRow(Gtk.Box):
    def __init__(self, subject, time_text, focused=False):
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        # Apply CSS classes based on focus state
        self.set_css_classes(["timer-row-focused" if focused else "timer-row"])

        # Subject label
        subject_label = Gtk.Label(label=subject)
        subject_label.set_css_classes(["subject-focused" if focused else "subject"])
        subject_label.set_halign(Gtk.Align.CENTER)

        # Time label
        time_label = Gtk.Label(label=time_text)
        time_label.set_css_classes(["time-focused" if focused else "time"])
        time_label.set_halign(Gtk.Align.CENTER)

        self.append(subject_label)
        self.append(time_label)


class StudyTimer(Gtk.Box):
    def __init__(self):
        super().__init__(orientation=Gtk.Orientation.VERTICAL)
        self.set_halign(Gtk.Align.CENTER)
        self.set_valign(Gtk.Align.CENTER)
        self.set_vexpand(True)
        self.set_focusable(True)

        # Defer focus grab until widget is realized
        GLib.idle_add(self.grab_focus)

        # Container to hold timer rows with spacing
        self.viewport = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=48)
        self.viewport.set_vexpand(True)
        self.viewport.set_valign(Gtk.Align.CENTER)
        self.append(self.viewport)

        # Initial timer data and focused index
        self.timers = [
            ("Math", "00:00:00"),
            ("Physics", "00:01:23"),
            ("Literature", "00:00:00"),
            ("Biology", "00:02:45"),
            ("History", "00:00:00"),
        ]
        self.focused_index = 2
        self.animating = False

        self.render_rows()

        # Keyboard input controller for navigation
        key_controller = Gtk.EventControllerKey.new()
        key_controller.connect("key-pressed", self.on_key_press)
        self.add_controller(key_controller)

        # Mouse scroll controller for navigation
        scroll_controller = Gtk.EventControllerScroll.new(
            Gtk.EventControllerScrollFlags.VERTICAL
        )
        scroll_controller.connect("scroll", self.on_scroll)
        self.add_controller(scroll_controller)

        # Swipe gesture controller for vertical swiping
        swipe_gesture = Gtk.GestureSwipe.new()
        swipe_gesture.set_propagation_phase(Gtk.PropagationPhase.CAPTURE)
        swipe_gesture.connect("swipe", self.on_swipe)
        self.add_controller(swipe_gesture)

    def render_rows(self):
        """Render timer rows depending on the number of timers."""
        for child in list(self.viewport):
            self.viewport.remove(child)

        self.rows = []
        n = len(self.timers)
        if n == 0:
            return

        self.focused_index %= max(n, 1)

        # Prepare list of (index, focused) tuples depending on timer count
        if n == 1:
            indices = [(0, True)]
        elif n == 2:
            indices = [
                (self.focused_index, True),
                (1 - self.focused_index, False),
            ]
        else:
            indices = [
                ((self.focused_index - 1) % n, False),
                (self.focused_index, True),
                ((self.focused_index + 1) % n, False),
            ]

        # Create and append rows
        for i, focused in indices:
            subject, time_text = self.timers[i]
            row = StudyTimerRow(subject, time_text, focused=focused)
            row.set_valign(Gtk.Align.CENTER)
            row.set_opacity(1.0 if focused else 0.5)
            self.viewport.append(row)
            self.rows.append(row)

    def animate_slide(self, direction):
        """Animate sliding timers up or down."""
        if self.animating or len(self.timers) <= 1:
            return

        self.animating = True
        start_time = GLib.get_monotonic_time()
        duration = 300  # milliseconds

        self.render_rows()
        children = list(self.viewport)
        expected_count = 2 if len(self.timers) == 2 else 3

        if len(children) != expected_count:
            print(f"Error: expected {expected_count} children, got {len(children)}")
            self.animating = False
            return

        distance = 100  # pixels, vertical slide distance

        def animate():
            now = GLib.get_monotonic_time()
            elapsed = (now - start_time) / 1000
            progress = min(elapsed / duration, 1.0)

            # Smooth easing function (ease in-out)
            eased = progress * progress * (3 - 2 * progress)
            offset = distance * eased
            translate = -offset if direction == "up" else offset

            for row in children:
                row.set_margin_top(abs(int(translate)))

            if progress >= 1.0:
                for row in children:
                    row.set_margin_top(0)

                increment = 1 if direction == "up" else -1
                self.focused_index = (self.focused_index + increment) % len(self.timers)

                self.render_rows()
                self.animating = False
                return False  # stop timeout

            return True  # continue timeout

        GLib.timeout_add(16, animate)

    def on_key_press(self, controller, keyval, keycode, state):
        if self.animating:
            return True

        key_mappings = {
            Gdk.KEY_Up: "down",
            Gdk.KEY_KP_Up: "down",
            Gdk.KEY_k: "down",
            Gdk.KEY_Down: "up",
            Gdk.KEY_KP_Down: "up",
            Gdk.KEY_j: "up",
            Gdk.KEY_Left: "down",
            Gdk.KEY_KP_Left: "down",
            Gdk.KEY_h: "down",
            Gdk.KEY_Right: "up",
            Gdk.KEY_KP_Right: "up",
            Gdk.KEY_l: "up",
        }

        if keyval in key_mappings:
            self.animate_slide(key_mappings[keyval])
            return True

        return False

    def on_scroll(self, controller, dx, dy):
        if self.animating:
            return True

        if dy > 0:
            self.animate_slide("up")  # scroll down => next
        elif dy < 0:
            self.animate_slide("down")  # scroll up => previous

        return True

    def on_swipe(self, gesture, velocity_x, velocity_y):
        if self.animating:
            return

        # Determine the direction based on the dominant axis
        if abs(velocity_y) > abs(velocity_x):
            direction = "down" if velocity_y > 0 else "up"
        else:
            direction = "down" if velocity_x > 0 else "up"

        self.animate_slide(direction)
