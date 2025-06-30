import subprocess
import os
import tkinter as tk
from tkinter import messagebox

def get_installed_applications():
    try:
        # Get a list of applications in the Applications folder
        applications_folder = "/Applications"
        applications = [app for app in os.listdir(applications_folder) if app.endswith(".app")]

        return applications
    except Exception as e:
        print("An error occurred:", e)
        return []

def delete_application(app_name):
    try:
        # Construct the path to the application in the Applications folder
        app_path = os.path.join("/Applications", app_name)
        
        # Check if the application exists
        if os.path.exists(app_path):
            # Prompt the user for confirmation before deleting the application
            confirmation = messagebox.askquestion("Confirmation", f"Are you sure you want to delete {app_name}?")
            if confirmation == "yes":
                # Delete the application
                subprocess.run(['rm', '-rf', app_path])
                messagebox.showinfo("Success", f"{app_name} deleted successfully.")
            else:
                messagebox.showinfo("Information", f"{app_name} was not deleted.")
        else:
            messagebox.showerror("Error", f"{app_name} not found.")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")

def run_script():
    global installed_apps
    installed_apps = get_installed_applications()
    if installed_apps:
        for app in installed_apps:
            var = tk.IntVar()
            checkboxes.append(var)
            tk.Checkbutton(frame, text=app, variable=var).pack(anchor='w')
        delete_button.pack()

def delete_selected():
    selected_apps = [app for app, var in zip(installed_apps, checkboxes) if var.get() == 1]
    for app in selected_apps:
        delete_application(app)

root = tk.Tk()
root.title("Installed Applications")

frame = tk.Frame(root)
frame.pack(padx=10, pady=10)

checkboxes = []

get_apps_button = tk.Button(frame, text="Get Installed Applications", command=run_script)
get_apps_button.pack()

delete_button = tk.Button(frame, text="Delete Selected Applications", command=delete_selected)

root.mainloop()
