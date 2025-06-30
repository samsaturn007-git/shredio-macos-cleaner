import platform
import tkinter as tk
from tkinter import messagebox
import subprocess

def get_macos_version():
    return platform.mac_ver()[0]

def get_latest_macos_version():
    try:
        cmd = "/usr/sbin/softwareupdate -l"
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            lines = result.stdout.split("\n")
            for line in lines:
                if "Title: macOS" in line:
                    latest_version = line.split(",")[0].split(":")[1].strip()
                    return latest_version
    except Exception as e:
        print("Error:", e)
    return None

def check_for_update():
    current_version = get_macos_version()
    latest_version = get_latest_macos_version()
    
    if latest_version:
        if current_version == latest_version:
            messagebox.showinfo("Update Check", f"You are up to date. Running macOS {current_version}")
        else:
            answer = messagebox.askyesno("Update Check", f"A new update is available.\nYour current macOS version: {current_version}\nLatest version: {latest_version}\nWould you like to update?")
            if answer:
                subprocess.run("/usr/sbin/softwareupdate -i -a", shell=True)
            else:
                messagebox.showinfo("Update Check", "Update Cancelled")
    else:
        messagebox.showerror("Update Check", "Unable to retrieve the latest macOS version. Please check manually.")

def main():
    root = tk.Tk()
    root.withdraw()  # Hide the main window

    check_for_update()

if __name__ == "__main__":
    main()
