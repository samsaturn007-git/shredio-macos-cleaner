import platform
import subprocess
import os
import re
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk

class SystemInfoGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("System Information")
        self.root.geometry("800x600")

        self.create_widgets()
        self.update_information()

    def create_widgets(self):
        self.info_frame = ttk.Frame(self.root)
        self.info_frame.pack(pady=20)

        # Labels for system information
        self.labels = {
            "Username of admin:": tk.StringVar(),
            "OS Version:": tk.StringVar(),
            "Architecture:": tk.StringVar(),
            "Device Identification Name (Host):": tk.StringVar(),
            "Kernel Version:": tk.StringVar(),
            "Uptime (Days):": tk.StringVar(),
            "Uptime (Hours):": tk.StringVar(),
            "Number of Packages installed from Brew:": tk.StringVar(),
            "Shell Version:": tk.StringVar(),
            "Display Resolution:": tk.StringVar(),
            "Desktop Environment (DE):": tk.StringVar(),
            "Window Manager (WM):": tk.StringVar(),
            "CPU Information:": tk.StringVar(),
            "GPU Information:": tk.StringVar(),
            "Total Memory (GB):": tk.StringVar()
        }

        # Load image
        self.image = Image.open("/Users/samuelsaturn/Documents/PYTHON/pyimg/apple_logo.png")  # Make sure you have the apple_logo.png file in the same directory
        self.image = self.image.resize((300, 300))

        # Convert image for tkinter
        self.logo_img = ImageTk.PhotoImage(self.image)

        # Apple logo label
        self.logo_label = ttk.Label(self.info_frame, image=self.logo_img)
        self.logo_label.grid(row=0, column=0, rowspan=len(self.labels), padx=10, pady=5)

        # Create and grid labels
        row = 0
        for label_text, text_variable in self.labels.items():
            ttk.Label(self.info_frame, text=label_text).grid(row=row, column=1, sticky="w", padx=10, pady=5)
            ttk.Label(self.info_frame, textvariable=text_variable).grid(row=row, column=2, sticky="w", padx=10, pady=5)
            row += 1

    def update_information(self):
        # Get system information
        try:
            # Get username of admin
            username = subprocess.check_output(["whoami"]).decode("utf-8").strip()
            self.labels["Username of admin:"].set(username)

            # Get macOS version and architecture
            macos_version = platform.mac_ver()[0]
            architecture = platform.machine()
            self.labels["OS Version:"].set(macos_version)
            self.labels["Architecture:"].set(architecture)

            # Get device identification name (hostname)
            hostname = platform.node()
            self.labels["Device Identification Name (Host):"].set(hostname)

            # Get kernel version
            kernel_version = platform.release()
            self.labels["Kernel Version:"].set(kernel_version)

            # Get uptime
            uptime_output = subprocess.check_output(["uptime"]).decode("utf-8")
            uptime_days = re.findall(r"up (\d+) days", uptime_output)
            uptime_hours = re.findall(r"(\d+):(\d+)", uptime_output)
            uptime_days = int(uptime_days[0]) if uptime_days else 0
            uptime_hours = int(uptime_hours[0][0]) if uptime_hours else 0
            self.labels["Uptime (Days):"].set(str(uptime_days))
            self.labels["Uptime (Hours):"].set(str(uptime_hours))

            # Get number of packages installed from brew
            brew_packages = subprocess.check_output(["brew", "list"]).decode("utf-8").strip().split('\n')
            num_brew_packages = len(brew_packages)
            self.labels["Number of Packages installed from Brew:"].set(str(num_brew_packages))

            # Get shell version
            shell_version = os.environ.get("SHELL")
            self.labels["Shell Version:"].set(shell_version)

            # Get display resolution
            display_resolution = subprocess.check_output(["osascript", "-e", 'tell application "Finder" to get bounds of window of desktop']).decode("utf-8").strip()
            display_resolution = re.search(r"\d+\s*,\s*\d+", display_resolution).group().replace(",", "x")
            self.labels["Display Resolution:"].set(display_resolution)

            # Get Desktop Environment (DE) and Window Manager (WM) details
            desktop_environment = "Aqua"  # macOS GUI is based on Aqua
            window_manager = "Quartz Compositor"  # Core graphics engine in macOS
            self.labels["Desktop Environment (DE):"].set(desktop_environment)
            self.labels["Window Manager (WM):"].set(window_manager)

            # Get CPU information
            cpu_info = subprocess.check_output(["sysctl", "machdep.cpu.brand_string"]).decode("utf-8").strip()
            self.labels["CPU Information:"].set(cpu_info)

            # Get GPU information
            gpu_info = subprocess.check_output(["system_profiler", "SPDisplaysDataType"]).decode("utf-8")
            gpu_model = re.search(r"Chipset Model: (.+)", gpu_info).group(1).strip()
            self.labels["GPU Information:"].set(gpu_model)

            # Get total memory
            total_memory = subprocess.check_output(["sysctl", "hw.memsize"]).decode("utf-8").strip()
            total_memory_gb = int(total_memory.split(":")[1].strip()) / (1024 ** 3)
            self.labels["Total Memory (GB):"].set(str(total_memory_gb))

        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    root = tk.Tk()
    app = SystemInfoGUI(root)
    root.mainloop()
