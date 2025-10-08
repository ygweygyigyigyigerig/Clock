from gi.repository import Gtk

class MainWindow(Gtk.ApplicationWindow):
    def __init__(self, app):
        super().__init__(application=app)
        self.set_title("My GTK App")

        # Example: Add a sidebar widget
        from .sidebar import Sidebar
        sidebar = Sidebar()

        # You could use a Box or Paned layout to add widgets
        box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        box.append(sidebar)

        btn = Gtk.Button(label="Main Button")
        btn.set_can_shrink(True)
        btn.set_size_request(100, 50) 
        box.append(btn)

        self.set_child(box)

