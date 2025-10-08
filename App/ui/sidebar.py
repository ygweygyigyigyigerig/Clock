from gi.repository import Gtk

class Sidebar(Gtk.Box):
    def __init__(self):
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=6)

        btn1 = Gtk.Button(label="Home")
        btn2 = Gtk.Button(label="Settings")

        self.append(btn1)
        self.append(btn2)

