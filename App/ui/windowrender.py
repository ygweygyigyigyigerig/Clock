import os
from gi.repository import Gtk, Gdk

class MainWindow(Gtk.ApplicationWindow):
    def __init__(self, app):
        super().__init__(application=app)
        self.set_title("My GTK App")
        self.load_css()
        # Example: Add a sidebar widget
        from .sidebar import Sidebar
        sidebar = Sidebar()

        # You could use a Box or Paned layout to add widgets
        box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        box.append(sidebar)

        btn = Gtk.Button(label="Main Button")
        btn.set_can_shrink(True)
        box.append(btn)
        
        self.set_child(box)

    def load_css(self):
        css_provider = Gtk.CssProvider()
        css_path = os.path.join(os.path.dirname(__file__), 'style.css')
    
        css_provider.load_from_path(css_path) 
        
        Gtk.StyleContext.add_provider_for_display(
            Gdk.Display.get_default(),
            css_provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )

