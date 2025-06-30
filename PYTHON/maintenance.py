import subprocess
import tkinter as tk
from tkinter import messagebox

def get_login_items():
    # Execute osascript command to retrieve login items
    cmd = 'osascript -e \'tell application "System Events" to get the name of every login item\''
    result = subprocess.run(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
    
    if result.returncode == 0:
        login_items = result.stdout.strip().split(", ")
        return login_items
    else:
        print("Error occurred while retrieving login items:", result.stderr)
        return None

def delete_selected_items():
    selected_items = [login_items[i] for i, var in enumerate(checkbox_vars) if var.get()]
    if not selected_items:
        messagebox.showinfo("No Items Selected", "Please select items to delete.")
        return
    
    confirmation = messagebox.askyesno("Confirmation", "Are you sure you want to delete selected items?")
    if confirmation:
        for item in selected_items:
            # Execute osascript command to delete login item
            cmd = 'osascript -e \'tell application "System Events" to delete login item "{}"\''.format(item)
            subprocess.run(cmd, shell=True)
        
        messagebox.showinfo("Items Removed", "Selected items have been removed.")
        root.destroy()

def main():
    global root
    global login_items
    global checkbox_vars
    
    root = tk.Tk()
    root.title("Login Items Manager")
    
    login_items = get_login_items()
    if login_items:
        tk.Label(root, text="Select items to delete:").pack()
        checkbox_vars = []
        for item in login_items:
            var = tk.BooleanVar()
            checkbox_vars.append(var)
            tk.Checkbutton(root, text=item, variable=var).pack(anchor='w')
        
        tk.Button(root, text="Delete Selected Items", command=delete_selected_items).pack()
    else:
        messagebox.showerror("Error", "Failed to retrieve login items.")
    
    root.mainloop()

if __name__ == "__main__":
    main()
