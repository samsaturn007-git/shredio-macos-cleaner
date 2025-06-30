import os
import shutil
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import logging

logging.basicConfig(level=logging.DEBUG)

class ApplicationUninstaller(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Application Uninstaller")
        self.geometry("600x400")
        
        self.applications_folder = "/Applications"
        self.icon_directories = [
            "/path/to/first/icon/directory",
            "/path/to/second/icon/directory"
        ]  # Additional icon directories
        self.selected_apps = set()  # To store selected applications
        self.icon_cache = {}  # To store loaded icons
        
        self.create_widgets()
        self.load_applications()

    def create_widgets(self):
        self.frame = tk.Frame(self)
        self.frame.pack(fill="both", expand=True)

        self.scrollbar = tk.Scrollbar(self.frame, orient="vertical")
        self.scrollbar.pack(side="right", fill="y")

        self.canvas = tk.Canvas(self.frame, yscrollcommand=self.scrollbar.set)
        self.canvas.pack(side="left", fill="both", expand=True)

        self.app_list_frame = tk.Frame(self.canvas)
        self.canvas.create_window((0,0), window=self.app_list_frame, anchor="nw")

        self.scrollbar.config(command=self.canvas.yview)
        self.canvas.bind_all("<MouseWheel>", self.on_mousewheel)

        self.uninstall_button = ttk.Button(self, text="Uninstall Selected", command=self.uninstall_selected)
        self.uninstall_button.pack(side="bottom", pady=10)

    def load_applications(self):
        total_apps = 0
        logging.debug("Loading applications...")
        for app_name in os.listdir(self.applications_folder):
            if app_name.endswith(".app"):
                app_path = os.path.join(self.applications_folder, app_name)
                if os.path.isdir(app_path):
                    self.add_application_to_list(app_name)
                    total_apps += 1
                else:
                    logging.warning(f"Found {app_name} but it's not a directory.")
            else:
                logging.debug(f"Skipping {app_name}")

        print("Total number of applications:", total_apps)

    def add_application_to_list(self, app_name):
        app_frame = tk.Frame(self.app_list_frame)
        app_frame.pack(fill="x", padx=10, pady=5)

        checkbox_var = tk.BooleanVar(value=False)
        checkbox = tk.Checkbutton(app_frame, variable=checkbox_var, onvalue=True, offvalue=False,
                                  command=lambda: self.toggle_app_selection(app_name, checkbox_var))
        checkbox.pack(side="left")

        icon = self.get_icon(app_name)

        icon_label = tk.Label(app_frame, image=icon)
        icon_label.image = icon  # Keep a reference to the image
        icon_label.pack(side="left")

        app_label = tk.Label(app_frame, text=app_name)
        app_label.pack(side="left", padx=10)

    def get_icon(self, app_name):
        if app_name not in self.icon_cache:
            for directory in [self.applications_folder] + self.icon_directories:
                icon_path = os.path.join(directory, app_name, "Contents/Resources/AppIcon.icns")
                if os.path.exists(icon_path):
                    icon = Image.open(icon_path)
                    icon = icon.resize((32, 32), Image.BICUBIC)
                    self.icon_cache[app_name] = ImageTk.PhotoImage(icon)
                    break
            else:
                # If no icon is found, use a custom icon or system default icon
                self.icon_cache[app_name] = self.get_system_icon()
        
        return self.icon_cache[app_name]

    def get_system_icon(self):
        # Load your custom icon image file
        custom_icon_path = r"/Users/samuelsaturn/Documents/PYTHON/pyimg/icons8-app-store-32.png"
        if os.path.exists(custom_icon_path):
            custom_icon = Image.open(custom_icon_path)
            custom_icon = custom_icon.resize((32, 32), Image.BICUBIC)
            return ImageTk.PhotoImage(custom_icon)
        else:
            logging.warning("Custom icon file not found.")
            # Return a system default icon (you can replace it with your preferred system icon)
            return ImageTk.PhotoImage(Image.new("RGB", (32, 32), color="gray"))

    def on_mousewheel(self, event):
        if event.delta > 0:
            self.canvas.yview_scroll(-1, "units")
        elif event.delta < 0:
            self.canvas.yview_scroll(1, "units")

    def toggle_app_selection(self, app_name, checkbox_var):
        if checkbox_var.get():
            self.selected_apps.add(app_name)
        else:
            self.selected_apps.remove(app_name)

    def uninstall_selected(self):
        total_reclaimed_space = 0  # To store total reclaimed space
        for app_name in self.selected_apps:
            app_path = os.path.join(self.applications_folder, app_name)
            if os.path.exists(app_path):
                try:
                    # Calculate size before deletion
                    size_before = self.get_directory_size(app_path)
                    shutil.rmtree(app_path)
                    # Calculate size after deletion
                    size_after = self.get_directory_size(app_path)
                    # Calculate reclaimed space
                    reclaimed_space = size_before - size_after
                    total_reclaimed_space += reclaimed_space
                    logging.info(f"Uninstalled {app_name}")
                    messagebox.showinfo("Uninstall", f"{app_name} has been uninstalled. Reclaimed space: {self.format_size(reclaimed_space)}")
                except Exception as e:
                    logging.error(f"Failed to uninstall {app_name}: {e}")
                    messagebox.showerror("Uninstall Error", f"Failed to uninstall {app_name}.")
            else:
                logging.warning(f"{app_name} not found for uninstallation.")
        
        # Clear the selected apps set
        self.selected_apps.clear()
        # Clear the icon cache
        self.icon_cache.clear()
        # Clear the existing list of applications
        for widget in self.app_list_frame.winfo_children():
            widget.destroy()
        # Reload applications
        self.load_applications()

    def get_directory_size(self, directory):
        total_size = 0
        for dirpath, dirnames, filenames in os.walk(directory):
            for filename in filenames:
                filepath = os.path.join(dirpath, filename)
                total_size += os.path.getsize(filepath)
        return total_size

    def format_size(self, size_bytes):
        if size_bytes < 1024:
            return f"{size_bytes} B"
        elif size_bytes < 1024 * 1024:
            return f"{size_bytes / 1024:.2f} KB"
        elif size_bytes < 1024 * 1024 * 1024:
            return f"{size_bytes / (1024 * 1024):.2f} MB"
        else:
            return f"{size_bytes / (1024 * 1024 * 1024):.2f} GB"

if __name__ == "__main__":
    app = ApplicationUninstaller()
    app.mainloop()
