import gi
import os
import fcntl
import subprocess

gi.require_version("Gtk", "4.0")
from gi.repository import Gtk, GLib


class Bridge(Gtk.Box):
    def __init__(self):
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.set_hexpand(True)
        self.set_vexpand(True)

        # Terminal output
        self.textbuffer = Gtk.TextBuffer()
        self.textview = Gtk.TextView(buffer=self.textbuffer)
        self.textview.set_editable(False)
        self.textview.set_cursor_visible(False)
        self.textview.set_wrap_mode(Gtk.WrapMode.CHAR)

        scrolled = Gtk.ScrolledWindow()
        scrolled.set_vexpand(True)
        scrolled.set_hexpand(True)
        scrolled.set_child(self.textview)
        self.append(scrolled)

        # Command entry
        self.entry = Gtk.Entry()
        self.entry.set_placeholder_text("Enter command here...")
        self.entry.set_hexpand(True)
        self.entry.connect("activate", self.on_command_entered)
        self.append(self.entry)

        self.print_text(
            "Awaiting officer commands. Type your orders and press Enter.\n\n"
        )

        self.progress_id = None  # GLib timeout ID for %

    def print_text(self, text):
        end_iter = self.textbuffer.get_end_iter()
        self.textbuffer.insert(end_iter, text)
        mark = self.textbuffer.create_mark(None, self.textbuffer.get_end_iter(), False)
        self.textview.scroll_to_mark(mark, 0.0, True, 0.0, 1.0)

    def on_command_entered(self, entry):
        cmd = entry.get_text().strip()
        if not cmd:
            return
        self.print_text(f"$ {cmd}\n")
        entry.set_text("")
        self.run_async_command(cmd)

    def run_async_command(self, command):
        try:
            (pid, stdin_fd, stdout_fd, stderr_fd) = GLib.spawn_async(
                argv=["/bin/sh", "-c", command],
                flags=GLib.SpawnFlags.DO_NOT_REAP_CHILD | GLib.SpawnFlags.SEARCH_PATH,
                standard_output=True,
                standard_error=True,
            )
        except Exception as e:
            self.print_text(f"Error: {e}\n")
            return

        # Set output as non-blocking
        for fd in (stdout_fd, stderr_fd):
            flags = fcntl.fcntl(fd, fcntl.F_GETFL)
            fcntl.fcntl(fd, fcntl.F_SETFL, flags | os.O_NONBLOCK)

        # Start printing % every 300ms
        def show_progress():
            self.print_text("%")
            return True  # keep going

        self.progress_id = GLib.timeout_add(300, show_progress)

        # Read output
        def read_output(fd, condition):
            try:
                output = os.read(fd, 4096).decode("utf-8")
                if output:
                    self.print_text(output)
                return True
            except BlockingIOError:
                return True
            except Exception:
                return False

        GLib.io_add_watch(stdout_fd, GLib.IO_IN | GLib.IO_HUP, read_output)
        GLib.io_add_watch(stderr_fd, GLib.IO_IN | GLib.IO_HUP, read_output)

        # Clean up when done
        def on_child_exit(pid, status):
            if self.progress_id:
                GLib.source_remove(self.progress_id)
                self.progress_id = None
                self.print_text("\n")  # Line break after %s
            os.close(stdout_fd)
            os.close(stderr_fd)

        GLib.child_watch_add(pid, on_child_exit)
