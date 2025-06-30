import platform
import tkinter as tk
from tkinter import *
from tkinter import Button, FLAT
from PIL import Image, ImageTk
import os
from tkinter import filedialog
from pydrive.auth import GoogleAuth
from pydrive.drive import GoogleDrive
from pydrive.settings import InvalidConfigError
import shutil
import sqlite3
import glob
from tkinter import ttk,messagebox
from tkinter import simpledialog
import subprocess
import logging

def create_smooth_horizontal_gradient_rectangle(canvas, x, y, width, height, color1, color2):
    num_steps = 1000

    r1, g1, b1 = int(color1[1:3], 16), int(color1[3:5], 16), int(color1[5:7], 16)
    r2, g2, b2 = int(color2[1:3], 16), int(color2[3:5], 16), int(color2[5:7], 16)

    r_step = (r2 - r1) / num_steps
    g_step = (g2 - g1) / num_steps
    b_step = (b2 - b1) / num_steps

    for i in range(num_steps):
        r = int(r1 + i * r_step)
        g = int(g1 + i * g_step)
        b = int(b1 + i * b_step)

        color = "#{:02x}{:02x}{:02x}".format(r, g, b)

        canvas.create_rectangle(x + (i * width / num_steps), y,
                                x + ((i + 1) * width / num_steps), y + height,
                                fill=color, outline="")

def create_vertical_gradient_rectangle(canvas, x, y, width, height, color1, color2):
    num_steps = 200

    r1, g1, b1 = int(color1[1:3], 16), int(color1[3:5], 16), int(color1[5:7], 16)
    r2, g2, b2 = int(color2[1:3], 16), int(color2[3:5], 16), int(color2[5:7], 16)

    r_step = (r2 - r1) / num_steps
    g_step = (g2 - g1) / num_steps
    b_step = (b2 - b1) / num_steps
    

    for i in range(num_steps):
        r = int(r1 + i * r_step)
        g = int(g1 + i * g_step)
        b = int(b1 + i * b_step)
    

        color = "#{:02x}{:02x}{:02x}".format(r, g, b)

        canvas.create_rectangle(x, y + (i * height / num_steps),
                                x + width, y + ((i + 1) * height / num_steps),
                                fill=color, outline="")

def resize_image(icon_filename, new_size):
    original_image = PhotoImage(file=icon_filename)
    resized_image = original_image.subsample(int(original_image.width() / new_size[0]),
                                              int(original_image.height() / new_size[1]))
    return resized_image

def on_enter(event, button):
    button.config(bg='white')

def on_leave(event, button):
    button.config(bg='#004ff9')  # Change it back to the original color

def on_button_click(button, buttons_list):
    for btn in buttons_list:
        btn.config(relief=tk.RAISED, bd=0)  # Reset relief and border for all buttons

    button.config(relief=tk.SUNKEN, bd=3)  # Set the clicked button's relief and border
   
    if button["text"] == "System Junk":
        system_junk_frame = create_system_junk_frame(root)
        system_junk_frame.tkraise
        main_canvas.lower()
    elif button["text"] == "   Trash Bin":
        trash_bin_frame = create_trash_bin_frame(root)
        trash_bin_frame.tkraise
        main_canvas.lower()
    elif button["text"] == "     Security":
        security_frame = create_security_frame(root)
        security_frame.tkraise
        main_canvas.lower()
    elif button["text"] == "Maintenance":
        maintenance_frame = create_maintenance_frame(root)
        maintenance_frame.tkraise
        main_canvas.lower()
    elif button["text"] == "  Uninstaller":
        uninstaller_frame = create_uninstaller_frame(root)
        uninstaller_frame.tkraise
        main_canvas.lower()
    elif button["text"] == "    Updater":
        updater_frame = create_updater_frame(root)
        updater_frame.tkraise
        main_canvas.lower()
    elif button["text"] == "Extensions":
        extensions_frame = create_extensions_frame(root)
        extensions_frame.tkraise
        main_canvas.lower()
    elif button["text"] == "System info":
        file_space_frame = create_system_space_frame(root)
        file_space_frame.tkraise
        main_canvas.lower()
    elif button["text"] == "Large Files":
        large_files_frame = create_large_files_frame(root)
        large_files_frame.tkraise
        main_canvas.lower()
    elif button["text"] == "       Cloud":
        cloud_frame = create_cloud_frame(root)
        cloud_frame.tkraise
        main_canvas.lower()

def create_system_junk_frame(root):
    system_junk_frame = tk.Frame(root, bg="#28282B")
    system_junk_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label = tk.Label(system_junk_frame, text="System Junk", font=("New York", 70), fg="#FB4570", bg="#28282B", bd=10)
    main_label.place(x=175, y=50)
    info_label1 = tk.Label(system_junk_frame, text="Sweep away the digital dust, amp up performance,", font=("New York", 20, "bold"), fg="#EF7C8E", bg="#28282B")
    info_label1.place(x=200, y=145)
    info_label2 = tk.Label(system_junk_frame, text="and reclaim that precious free space!!", font=("New York", 20, "bold"), fg="#EF7C8E", bg="#28282B")
    info_label2.place(x=200, y=177)  

    def cmd1():
        def create_system_junk_functional_frame(parent_frame):
            new_frame = tk.Frame(parent_frame, bg="#2E765E")
            new_frame.place(x=0, y=0, relwidth=1, relheight=1)

            # Calculate the total size of deleted files in megabytes
            total_deleted_bytes = 0

            for directory, name in directories:
                if os.path.exists(directory):
                    _, _, total_bytes = count_files_and_folders(directory)
                    total_deleted_bytes += total_bytes

            total_deleted_mb = total_deleted_bytes / (1024 * 1024)
            total_deleted_gb = total_deleted_bytes / (1024 * 1024 * 1024)

            # Display the total size of deleted files
            total_size_label = tk.Label(new_frame, text=f"Total Size of Deleted Files: {total_deleted_mb:.2f} MB ({total_deleted_gb:.2f} GB)", font=("Arial", 40), fg="white", bg="#2E765E")
            # Pack the label
            total_size_label.pack()

            # Print the total deleted MB in a new line
            print(f"Total Deleted MB: {total_deleted_mb:.2f} MB")
            
            clean_info = ImageTk.PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/juicy-woman-vacuuming-at-home.png")
            clean_info_label = tk.Label(system_junk_frame, image=clean_info, bg="#2E765E")
            clean_info_label.photo = clean_info  # To prevent garbage collection
            clean_info_label.place(x=240, y=370)
            
            clean1_info = ImageTk.PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/juicy-woman-is-reading-a-book-at-home11.png")
            clean1_info_label = tk.Label(system_junk_frame, image=clean1_info, bg="#2E765E")
            clean1_info_label.photo = clean1_info  # To prevent garbage collection
            clean1_info_label.place(x=700, y=390)
            


            return new_frame

        print('Button 1 clicked')

        # Delete files and folders first
        for directory, name in directories:
            if os.path.exists(directory):
                num_files, num_folders, total_bytes = count_files_and_folders(directory)
                total_gb = total_bytes / (1024 * 1024 * 1024)  # Convert bytes to gigabytes
                if total_gb >= 1:
                    message = f"{name} Found: {num_files} files, {num_folders} folders, {total_gb:.2f} GB\nDo you want to permanently delete all found items in {directory}?"
                else:
                    total_mb = total_bytes / (1024 * 1024)
                    message = f"{name} Found: {num_files} files, {num_folders} folders, {total_mb:.2f} MB\nDo you want to permanently delete all found items in {directory}?"

                # Show found items and confirmation prompt
                print(message)
                confirm_delete(directory, message)
            else:
                messagebox.showinfo("Directory Not Found", f"Directory '{directory}' does not exist.")

        # After deletion is complete, create the functional frame
        new_frame = create_system_junk_functional_frame(system_junk_frame)

        
    def bttn(x, y, img1, img2, cmd):
        image_a = ImageTk.PhotoImage(Image.open(img1))
        image_b = ImageTk.PhotoImage(Image.open(img2)) 
        def on_enter(e):
            mybtn.focus_set()
            mybtn.config(image=image_b)
        def on_leave(e):
            mybtn.config(image=image_a)  
        def on_click(e):
            cmd() 
        mybtn = Button(system_junk_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=1, command=cmd, relief=tk.FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.bind('<Button-1>', on_click)
        mybtn.place(x=x, y=y)
        mybtn.focus_set()
    
    # Define directories to search
    directories = [
        ("/Users/samuelsaturn/Library/Caches", "Cache"),
        ("/private/var/log", "User log files"),
        ("/Library/Logs", "System log files"),
        # Add more directories if needed
    ]

    # Call to create button
    bttn(270,550, r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group1(sys_junk).png", r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group2(sys_junk).png", cmd1)
    
    melon_info = ImageTk.PhotoImage(file= r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/melon_info.png")
    melon_info_label = tk.Label(system_junk_frame, image=melon_info, bg="#28282B")
    melon_info_label.photo = melon_info  # To prevent garbage collection
    melon_info_label.place(x=190, y=250)
    melon_info_label1 = tk.Label(system_junk_frame, text="Rejuvenates your system", font=("Gotham", 18), fg="#478778", bg="#28282B")
    melon_info_label1.place(x=270, y=260)
    melon_info_label2 = tk.Label(system_junk_frame, text="Breathe new life into your PC by sweeping away those temporary", font=("Arial", 14), fg="#A072BE", bg="#28282B")
    melon_info_label2.place(x=270, y=290)
    melon_info_label3 = tk.Label(system_junk_frame, text="files, say hello to space and smoother performance!.", font=("Arial", 14), fg="#A072BE", bg="#28282B")
    melon_info_label3.place(x=270, y=310)
    
    leaf_info = ImageTk.PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/leaf_info.png")
    leaf_info_label = tk.Label(system_junk_frame, image=leaf_info, bg="#28282B")
    leaf_info_label.photo = leaf_info  # To prevent garbage collection
    leaf_info_label.place(x=190, y=370)
    leaf_info_label1 = tk.Label(system_junk_frame, text="Resolves all kinds of errors", font=("Gotham", 18), fg="#478778", bg="#28282B")
    leaf_info_label1.place(x=270, y=380)
    leaf_info_label2 = tk.Label(system_junk_frame, text="Get rid of all those pesky errors and crashes that have been.", font=("Arial", 14), fg="#A072BE", bg="#28282B")
    leaf_info_label2.place(x=270, y=410)
    
    sys_image = ImageTk.PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/Main_home_image/SystemJunk.png")
    sys_image_label = tk.Label(system_junk_frame, image=sys_image, bg="#28282B")
    sys_image_label.photo = sys_image  # To prevent garbage collection
    sys_image_label.place(x=680, y=0)
    
    return system_junk_frame

def count_files_and_folders(directory):
    num_files = 0
    num_folders = 0
    total_bytes = 0
    for root, dirs, files in os.walk(directory):
        num_files += len(files)
        num_folders += len(dirs)
        for file in files:
            file_path = os.path.join(root, file)
            try:
                total_bytes += os.path.getsize(file_path)
            except (FileNotFoundError, PermissionError):
                print(f"Permission denied or File '{file_path}' not found. Skipping...")
                continue
    return num_files, num_folders, total_bytes

def delete_files_and_folders(directory):
    for root, dirs, files in os.walk(directory):
        for file in files:
            file_path = os.path.join(root, file)
            try:
                os.remove(file_path)
                print(f"Deleted file: {file_path}")
            except Exception as e:
                print(f"Failed to delete file: {file_path} - {e}")
        for dir in dirs:
            dir_path = os.path.join(root, dir)
            try:
                shutil.rmtree(dir_path)
                print(f"Deleted directory: {dir_path}")
            except Exception as e:
                print(f"Failed to delete directory: {dir_path} - {e}")

def confirm_delete(directory, message):
    confirm = messagebox.askyesno(
        "Confirmation", 
        message,
        icon='warning',    # Change the icon to a warning icon
        default='no'       # By default, set the focus on 'No' button
    )
    if confirm:
        delete_files_and_folders(directory)
        messagebox.showinfo(
            "Deletion Complete", 
            "All found items have been permanently deleted.",
            icon='info'    # Change the icon to an information icon
        )
    else:
        messagebox.showinfo(
            "Deletion Cancelled", 
            "Deletion process has been cancelled.",
            icon='info'    # Change the icon to an information icon
        )


def main():
    root = tk.Tk()
    root.geometry("800x600")
    root.title("System Junk Cleaner")

    system_junk_frame = create_system_junk_frame(root)

def create_trash_bin_frame(root):
    trash_bin_frame = tk.Frame(root, bg="#28282B")
    trash_bin_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label = tk.Label(trash_bin_frame, text="Trash Bin", font=("New York", 70), fg="#2E765E", bg="#28282B", bd=10)
    main_label.place(x=175, y=50)
    info_label1 = tk.Label(trash_bin_frame, text="Empty the trash bin and free up space on your PC -",
                           font=("New York", 20, "bold"), fg="#F1CCD7", bg="#28282B", )
    info_label1.place(x=200, y=145)
    info_label2 = tk.Label(trash_bin_frame, text="Recover valuable disk space and keep your system clutter-free.",
                           font=("New York", 20, "bold"), fg="#F1CCD7", bg="#28282B")
    info_label2.place(x=200, y=177)

    def cmd1():
        empty_trash()

    # Button creation function integrated
    def bttn(x, y, img1, img2, cmd):
        image_a = ImageTk.PhotoImage(Image.open(img1))
        image_b = ImageTk.PhotoImage(Image.open(img2))

        def on_enter(e):
            mybtn.config(image=image_b)  # Change the button image
            mybtn.focus_set()  # Set focus to the button

        def on_leave(e):
            mybtn.config(image=image_a)  # Change the button image back to default

        def on_click(e):
            cmd()  # Execute the command associated with the button

        mybtn = Button(trash_bin_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=1, command=cmd,
                       relief=tk.FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.bind('<Button-1>', on_click)
        mybtn.place(x=x, y=y)
        mybtn.focus_set()

    # Call to create button
    bttn(270, 550, r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group 1(trash).png",
         r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group 2(trash).png", cmd1)

    trash_can = ImageTk.PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/trash_can.png")
    trash_can_label = tk.Label(trash_bin_frame, image=trash_can, bg="#28282B")
    trash_can_label.photo = trash_can  # To prevent garbage collection
    trash_can_label.place(x=190, y=250)
    trash_can_label1 = tk.Label(trash_bin_frame, text="Empties all bins at once", font=("Gotham", 18),
                                 fg="#167D7F", bg="#28282B")
    trash_can_label1.place(x=270, y=260)
    trash_can_label2 = tk.Label(trash_bin_frame,
                                 text="There is no need to browse all drives and apps to look for their trash bins.",
                                 font=("Arial", 14), fg="#B6E2D3", bg="#28282B")
    trash_can_label2.place(x=270, y=290)

    window_image = ImageTk.PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/window.png")
    window_image_label = tk.Label(trash_bin_frame, image=window_image, bg="#28282B")
    window_image_label.photo = window_image  # To prevent garbage collection
    window_image_label.place(x=190, y=370)
    window_image_label1 = tk.Label(trash_bin_frame, text="Avoids various file errors", font=("Gotham", 18),
                                   fg="#167D7F", bg="#28282B")
    window_image_label1.place(x=270, y=380)
    window_image_label2 = tk.Label(trash_bin_frame,
                                    text="Prevents errors and crashes that occur due to the presence of temporary files.",
                                    font=("Arial", 14), fg="#B6E2D3", bg="#28282B")
    window_image_label2.place(x=270, y=410)

    fish1_img = ImageTk.PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/Main_home_image/TrashBin.png")
    fish1_img_label = tk.Label(trash_bin_frame, image=fish1_img, bg="#28282B")
    fish1_img_label.photo = fish1_img  # To prevent garbage collection
    fish1_img_label.place(x=760, y=0)

    return trash_bin_frame

# Define the empty_trash function
def empty_trash():
    trash_dir = os.path.expanduser("~/.Trash")
    trash_size = get_trash_size(trash_dir)
    if trash_size == 0:
        messagebox.showinfo("Empty Trash", "Trash is already empty.")
        return
    trash_size_str = format_size(trash_size)
    confirm_message = f"Are you sure you want to permanently delete all items in the trash bin?\n\nTotal size: {trash_size_str}"
    confirmed = messagebox.askokcancel("Confirm Empty Trash", confirm_message)
    if confirmed:
        for dirpath, _, _ in os.walk(trash_dir, topdown=False):  # walk folders from bottom-up
            for filename in os.listdir(dirpath):
                file_path = os.path.join(dirpath, filename)
                try:
                    if os.path.isfile(file_path):
                        os.remove(file_path)
                    elif os.path.isdir(file_path):
                        shutil.rmtree(file_path)
                except Exception as e:
                    print(f"Error deleting {file_path}: {e}")
        messagebox.showinfo("Trash Emptied", "The trash bin has been emptied successfully.")

# Define the get_trash_size function
def get_trash_size(trash_dir):
    total_size = 0
    for dirpath, _, filenames in os.walk(trash_dir):
        for filename in filenames:
            file_path = os.path.join(dirpath, filename)
            total_size += os.path.getsize(file_path)
    return total_size

# Define the format_size function
def format_size(size_in_bytes):
    if size_in_bytes < 1024:
        return f"{size_in_bytes} bytes"
    elif size_in_bytes < 1024 ** 2:  # Less than 1 MB
        return f"{size_in_bytes / 1024:.2f} KB"
    elif size_in_bytes < 1024 ** 3:  # Less than 1 GB
        return f"{size_in_bytes / (1024 ** 2):.2f} MB"
    else:
        return f"{size_in_bytes / (1024 ** 3):.2f} GB"

def create_security_frame(root):
    def create_security_functional_frame(parent_frame):
        new_frame = tk.Frame(parent_frame, bg="#28282B")
        new_frame.place(x=0, y=0, relwidth=1, relheight=1)

        canvas = tk.Canvas(new_frame, bg="#28282B")
        canvas.pack(side="left", fill="both", expand=True)

    def cmd1():
        print('Button 1 clicked')
        # Execute the function from code part 2 to clear Safari data
        clear_safari_data()
        # After deletion, navigate to the security functional frame
        create_security_functional_frame(security_frame)

    def bttn(x, y, img1, img2, cmd):
        image_a = ImageTk.PhotoImage(Image.open(img1))
        image_b = ImageTk.PhotoImage(Image.open(img2))

        def on_enter(e):
            mybtn.config(image=image_b)  
            mybtn.focus_set()

        def on_leave(e):
            mybtn.config(image=image_a)  

        def on_click(e):
            cmd()  

        mybtn = Button(security_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=1, command=cmd, relief=FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.bind('<Button-1>', on_click)
        mybtn.place(x=x, y=y)
        mybtn.focus_set()

    security_frame = tk.Frame(root, bg="#28282B")
    security_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label = tk.Label(security_frame, text="Security", font=("New York", 70), fg="#FF5F15", bg="#28282B", bd=10)
    main_label.place(x=175, y=50)
    info_label1 = tk.Label(security_frame, text="Perform an in-depth checkup of your pc", font=("New York", 20, "bold"), fg="#B8390E", bg="#28282B")
    info_label1.place(x=200, y=145)
    info_label2 = tk.Label(security_frame, text="for all kinds of vulnerabilites", font=("New York", 20, "bold"), fg="#B8390E", bg="#28282B")
    info_label2.place(x=200, y=177)

    bttn(270,550, r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group1(security).png", r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group2(security).png", cmd1)

    dog_image = Image.open(r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/priv1.png")
    dog_image_pil = ImageTk.PhotoImage(dog_image)
    dog_image_label = tk.Label(security_frame, image=dog_image_pil, bg="#28282B")
    dog_image_label.image = dog_image_pil
    dog_image_label.place(x=190, y=250)

    priv_image = Image.open(r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/priv.png")
    priv_image_pil = ImageTk.PhotoImage(priv_image)
    priv_image_label = tk.Label(security_frame, image=priv_image_pil, bg="#28282B")
    priv_image_label.image = priv_image_pil
    priv_image_label.place(x=190, y=370)

    dog_image_label1 = tk.Label(security_frame, text="Detects and removes malicious files", font=("Gotham", 18), fg="#DC4731", bg="#28282B")
    dog_image_label1.place(x=270, y=260)
    dog_image_label2 = tk.Label(security_frame, text="Allows to review, study and eliminate all of ", font=("Arial", 14), fg="#FFF3D9", bg="#28282B")
    dog_image_label2.place(x=270, y=290)
    dog_image_label3 = tk.Label(security_frame, text="the found threats in an instant.", font=("Gotham", 14), fg="#FFF3D9", bg="#28282B")
    dog_image_label3.place(x=270, y=310)

    priv_image_label1 = tk.Label(security_frame, text="Protects your privacy", font=("Gotham", 18), fg="#DC4731", bg="#28282B")
    priv_image_label1.place(x=270, y=380)
    priv_image_label2 = tk.Label(security_frame, text="Instantly remove your browsing history, along with ", font=("Arial", 14), fg="#FFF3D9", bg="#28282B")
    priv_image_label2.place(x=270, y=410)
    priv_image_label3 = tk.Label(security_frame, text="traces of your online and offline activities.", font=("Arial", 14), fg="#FFF3D9", bg="#28282B")
    priv_image_label3.place(x=270, y=430)

    tiger_image = Image.open(r"/Users/samuelsaturn/Documents/PYTHON/pyimg/Main_home_image/Security.png")
    tiger_image_pil = ImageTk.PhotoImage(tiger_image)
    tiger_image_label = tk.Label(security_frame, image=tiger_image_pil, bg="#28282B")
    tiger_image_label.image = tiger_image_pil
    tiger_image_label.place(x=700, y=0)

    return security_frame

def count_history_items(history_path):
    try:
        # Connect to the history database
        conn = sqlite3.connect(history_path)
        cursor = conn.cursor()

        # Execute SQL query to count history items
        cursor.execute("SELECT COUNT(*) FROM history_items;")
        count = cursor.fetchone()[0]

        return count

    except sqlite3.Error as e:
        print("Error counting history items:", e)
        return 0

    finally:
        if conn:
            conn.close()

def count_cookies(cookies_dirs):
    count = 0
    total_size = 0
    for cookies_dir in cookies_dirs:
        if os.path.exists(cookies_dir) and os.path.isdir(cookies_dir):
            for file in os.listdir(cookies_dir):
                file_path = os.path.join(cookies_dir, file)
                if os.path.isfile(file_path):
                    count += 1
                    total_size += os.path.getsize(file_path)
    return count, total_size

def format_size(size):
    # Convert bytes to human-readable format
    if size < 1024:
        return "{} bytes".format(size)
    elif size < 1024 * 1024:
        return "{:.2f} KB".format(size / 1024)
    elif size < 1024 * 1024 * 1024:
        return "{:.2f} MB".format(size / (1024 * 1024))
    else:
        return "{:.2f} GB".format(size / (1024 * 1024 * 1024))

def clear_safari_data():
    # Close Safari if it's open
    os.system("pkill Safari")

    # Path to Safari's databases and cookies
    history_path = os.path.expanduser("~/Library/Safari/History.db")
    cookies_dirs = [
        os.path.expanduser("~/Library/Cookies"),
        os.path.expanduser("~/Library/Containers/com.apple.Safari/Data/Library/Cookies")
    ]

    # Count history items and cookies before clearing
    initial_history_count = count_history_items(history_path)
    initial_cookies_count, initial_cookies_size = count_cookies(cookies_dirs)

    print("Initial number of history items:", initial_history_count)
    print("Initial number of cookies:", initial_cookies_count)
    print("Initial size of cookies:", format_size(initial_cookies_size))

    # Confirmation messagebox
    confirmation_message = "Are you sure you want to clear browsing history and cookies in Safari?\n\n"
    confirmation_message += f"Initial number of history items: {initial_history_count}\n"
    confirmation_message += f"Initial number of cookies: {initial_cookies_count}\n"
    confirmation_message += f"Initial size of cookies: {format_size(initial_cookies_size)}\n\n"
    confirmation_message += "This action cannot be undone."

    if not messagebox.askyesno("Confirmation", confirmation_message, icon='warning'):
        return

    try:
        # Connect to the history database
        conn = sqlite3.connect(history_path)
        cursor = conn.cursor()

        # Execute SQL query to delete all history
        cursor.execute("DELETE FROM history_items;")
        conn.commit()

        print("Safari browsing history cleared.")

        # Clear cookies
        deleted_cookies_count = 0
        deleted_cookies_size = 0
        for cookies_dir in cookies_dirs:
            if os.path.exists(cookies_dir) and os.path.isdir(cookies_dir):
                for file in os.listdir(cookies_dir):
                    file_path = os.path.join(cookies_dir, file)
                    if os.path.isfile(file_path):
                        deleted_cookies_count += 1
                        deleted_cookies_size += os.path.getsize(file_path)
                        os.remove(file_path)
                print("Safari cookies cleared from:", cookies_dir)
            else:
                print("Safari cookies directory not found:", cookies_dir)

        print("Total number of cookies deleted:", deleted_cookies_count)
        print("Total size of cookies deleted:", format_size(deleted_cookies_size))

        # Privacy updated confirmation with total deleted items space
        privacy_message = "Safari browsing history and cookies have been cleared successfully.\n\n"
        privacy_message += f"Total number of cookies deleted: {deleted_cookies_count}\n"
        privacy_message += f"Total size of cookies deleted: {format_size(deleted_cookies_size)}\n"
        messagebox.showinfo("Privacy Updated", privacy_message)

    except sqlite3.Error as e:
        print("Error:", e)

    finally:
        if conn:
            conn.close()

def create_maintenance_frame(root):
    maintenance_frame = tk.Frame(root, bg="#28282B")
    maintenance_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label = tk.Label(maintenance_frame, text="Maintenance", font=("New York", 70), fg="#0047AB", bg="#28282B", bd=10)
    main_label.place(x=175, y=50)

    info_label1 = tk.Label(maintenance_frame, text="Keep your PC in top shape with regular ", font=("New York", 20, "bold"), fg="#1C9B8E", bg="#28282B")
    info_label1.place(x=200, y=145)
    info_label2 = tk.Label(maintenance_frame, text="maintenance and optimization.", font=("New York", 20, "bold"), fg="#1C9B8E", bg="#28282B")
    info_label2.place(x=200, y=177)

    

    def create_maintenance_functional_frame(parent_frame):
        new_frame = tk.Frame(parent_frame, bg="#28282B")
        new_frame.place(x=0, y=0, relwidth=1, relheight=1)
        canvas = tk.Canvas(new_frame, bg="#28282B")
        canvas.pack(side="left", fill="both", expand=True)
        
        create_login_items_frame(new_frame)

    def create_login_items_frame(parent_frame):
        login_items_frame = tk.Frame(parent_frame, bg="#28282B")
        login_items_frame.place(x=300,y=100, anchor='center')
        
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
                parent_frame.destroy()

        login_items = get_login_items()
        if login_items:
            tk.Label(login_items_frame, text="Select items to delete:").pack()
            checkbox_vars = []
            for item in login_items:
                var = tk.BooleanVar()
                checkbox_vars.append(var)
                tk.Checkbutton(login_items_frame, text=item, variable=var).pack(anchor='w')
            
            tk.Button(login_items_frame, text="Delete Selected Items", command=delete_selected_items).pack()
        else:
            messagebox.showerror("Error", "Failed to retrieve login items.")

    def cmd1():
        # Function to show messagebox with information
        def show_message(message):
            messagebox.showinfo("Information", message)
        
        # Function to execute shell command and show appropriate messages
        def execute_command(command, success_message):
            try:
                subprocess.run(command, check=True)
                show_message(success_message)
            except subprocess.CalledProcessError as e:
                show_message(f"Error: {e}")

        # Ask for password
        password = simpledialog.askstring("Password", "Enter your password:", show='*')

        # Execute each command one by one
        execute_command(["sudo", "mdutil", "-E", "/"], "Spotlight reindexing initiated. This process may take some time.")
        execute_command(["tmutil", "thinlocalsnapshots", "/"], "Purgeable space freed successfully.")
        execute_command(["sudo", "killall", "-HUP", "mDNSResponder"], "DNS cache flushed successfully.")
        execute_command(["sudo", "rm", "-rf", "/Users/samuelsaturn/Library/LaunchAgents/*"], "All files in the folder have been deleted.")

        # Go to functional maintenance frame
        create_maintenance_functional_frame(maintenance_frame)

        # Show messagebox indicating system efficiency improved
        messagebox.showinfo("Success", "System efficiency has improved.")

    # Button creation function integrated
    def bttn(x, y, img1, img2, cmd):
        image_a = ImageTk.PhotoImage(Image.open(img1))
        image_b = ImageTk.PhotoImage(Image.open(img2))

        def on_enter(e):
            mybtn.config(image=image_b)  # Change the button image
            mybtn.focus_set()  # Set focus to the button

        def on_leave(e):
            mybtn.config(image=image_a)  # Change the button image back to default

        def on_click(e):
            cmd()  # Execute the command associated with the button

        mybtn = Button(maintenance_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=1, command=cmd, relief=tk.FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.bind('<Button-1>', on_click)
        mybtn.place(x=x, y=y)
        mybtn.focus_set()

    # Call to create button
    bttn(270, 550, r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group1(maintain).png",
         r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group2(maintain).png", cmd1)

    mario_image = PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/mario.png")
    mario_image_label = tk.Label(maintenance_frame, image=mario_image, bg="#28282B")
    mario_image_label.photo = mario_image  # To prevent garbage collection
    mario_image_label.place(x=190, y=250)
    mario_image_label1 = tk.Label(maintenance_frame, text="Optimizes your PC", font=("Gotham", 18), fg="#1477B2", bg="#28282B")
    mario_image_label1.place(x=270, y=260)
    mario_image_label2 = tk.Label(maintenance_frame, text="Boost your computer's speed by clearing out ", font=("Arial", 14), fg="#778A35", bg="#28282B")
    mario_image_label2.place(x=270, y=290)
    mario_image_label3 = tk.Label(maintenance_frame, text="the clutter: refresh the cache, tidy up RAM, and ", font=("Arial", 14), fg="#778A35", bg="#28282B")
    mario_image_label3.place(x=270, y=310)
    mario_image_label4 = tk.Label(maintenance_frame, text="streamline startup processes.", font=("Arial", 14), fg="#778A35", bg="#28282B")
    mario_image_label4.place(x=270, y=330)

    builder_image = PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/builder.png")
    builder_image_label = tk.Label(maintenance_frame, image=builder_image, bg="#28282B")
    builder_image_label.photo = builder_image  # To prevent garbage collection
    builder_image_label.place(x=190, y=370)
    builder_image_label1 = tk.Label(maintenance_frame, text="Fixes common PC issues", font=("Gotham", 18), fg="#1477B2", bg="#28282B")
    builder_image_label1.place(x=270, y=380)
    builder_image_label2 = tk.Label(maintenance_frame, text="Detects and fixes common issues that can ", font=("Arial", 14), fg="#778A35", bg="#28282B")
    builder_image_label2.place(x=270, y=410)
    builder_image_label3 = tk.Label(maintenance_frame, text="cause PC errors and crashes.", font=("Arial", 14), fg="#778A35", bg="#28282B")
    builder_image_label3.place(x=270, y=430)

    peacock_image = PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/Main_home_image/maintenaince.png")
    peacock_image_label = tk.Label(maintenance_frame, image=peacock_image, bg="#28282B")
    peacock_image_label.photo = peacock_image  # To prevent garbage collection
    peacock_image_label.place(x=680, y=0)

    return maintenance_frame

def create_uninstaller_frame(root):
    uninstaller_frame = tk.Frame(root, bg="#28282B")
    uninstaller_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label = tk.Label(uninstaller_frame, text="Uninstaller", font=("New York", 70), fg="#D27D2D", bg="#28282B", bd=10)
    main_label.place(x=175, y=50)
    info_label1 = tk.Label(uninstaller_frame, text="Maximize device efficiency by parting ways with unnecessary apps,",
                           font=("New York", 20, "bold"), fg="#E2CBBE", bg="#28282B", )
    info_label1.place(x=200, y=145)
    info_label2 = tk.Label(uninstaller_frame, text="reclaiming precious space, and unleashing full performance.",
                           font=("New York", 20, "bold"), fg="#E2CBBE", bg="#28282B")
    info_label2.place(x=200, y=177)

    def cmd1():
        print('Button 1 clicked')
        create_uninstaller_functional_frame(uninstaller_frame)

    # Button creation function integrated
    def bttn(x, y, img1, img2, cmd):
        image_a = ImageTk.PhotoImage(Image.open(img1))
        image_b = ImageTk.PhotoImage(Image.open(img2))

        def on_enter(e):
            mybtn.config(image=image_b)  # Change the button image
            mybtn.focus_set()  # Set focus to the button

        def on_leave(e):
            mybtn.config(image=image_a)  # Change the button image back to default

        def on_click(e):
            cmd()  # Execute the command associated with the button

        mybtn = tk.Button(uninstaller_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=1, command=cmd,
                          relief=tk.FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.bind('<Button-1>', on_click)
        mybtn.place(x=x, y=y)
        mybtn.focus_set()

    # Call to create button
    bttn(270, 550, r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group1(uninstaller).png",
         r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group2(uninstaller).png", cmd1)

    venom = tk.PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/venom.png")
    venom_label = tk.Label(uninstaller_frame, image=venom, bg="#28282B")
    venom_label.photo = venom  # To prevent garbage collection
    venom_label.place(x=190, y=250)
    venom_label1 = tk.Label(uninstaller_frame, text="Purge all programs simultaneously.", font=("Gotham", 18),
                            fg="#E97451", bg="#28282B")
    venom_label1.place(x=270, y=260)
    venom_label2 = tk.Label(uninstaller_frame,
                            text="Free up your device's breathing room and enhance its performance by bidding ",
                            font=("Arial", 14), fg="#D8B08A", bg="#28282B")
    venom_label2.place(x=270, y=290)
    venom_label3 = tk.Label(uninstaller_frame,
                            text="adieu to unwanted apps, reclaiming valuable space, and unlocking full potential.",
                            font=("Arial", 14), fg="#D8B08A", bg="#28282B")
    venom_label3.place(x=270, y=310)

    fish_bear = tk.PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/fish_bear.png")
    fish_bear_label = tk.Label(uninstaller_frame, image=fish_bear, bg="#28282B")
    fish_bear_label.photo = fish_bear  # To prevent garbage collection
    fish_bear_label.place(x=190, y=370)
    fish_bear_label1 = tk.Label(uninstaller_frame, text="Clutter and strees free system", font=("Gotham", 18),
                                fg="#E97451", bg="#28282B")
    fish_bear_label1.place(x=270, y=380)
    fish_bear_label2 = tk.Label(uninstaller_frame,
                                text="Toss out those unwanted apps and programs cluttering up your device,",
                                font=("Arial", 14), fg="#D8B08A", bg="#28282B")
    fish_bear_label2.place(x=270, y=410)
    fish_bear_label3 = tk.Label(uninstaller_frame, text="clearing the path for smoother operations.", font=("Arial", 14),
                                fg="#D8B08A", bg="#28282B")
    fish_bear_label3.place(x=270, y=430)

    bear_image = tk.PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/Main_home_image/Uninstaller.png")
    bear_image_label = tk.Label(uninstaller_frame, image=bear_image, bg="#28282B")
    bear_image_label.photo = bear_image  # To prevent garbage collection
    bear_image_label.place(x=780, y=0)

    return uninstaller_frame

logging.basicConfig(level=logging.DEBUG)
def create_uninstaller_functional_frame(parent_frame):
    new_frame = tk.Frame(parent_frame, bg="#28282B")
    new_frame.place(x=0, y=0, relwidth=1, relheight=1)

    app_uninstaller = ApplicationUninstaller(new_frame)
    app_uninstaller.pack(fill="both", expand=True)

    return new_frame


class ApplicationUninstaller(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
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
        self.scrollbar = tk.Scrollbar(self, orient="vertical")
        self.scrollbar.pack(side="right", fill="y")

        self.canvas = tk.Canvas(self, yscrollcommand=self.scrollbar.set)
        self.canvas.pack(side="left", fill="both", expand=True)

        self.app_list_frame = tk.Frame(self.canvas)
        self.canvas.create_window((200, 0), window=self.app_list_frame, anchor="nw")

        self.scrollbar.config(command=self.canvas.yview)
        self.canvas.bind_all("<MouseWheel>", self.on_mousewheel)

        self.uninstall_button = ttk.Button(self, text="Uninstall Selected", command=self.uninstall_selected)
        self.uninstall_button.pack(side="bottom", padx=200,pady=10)
        
        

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
                    messagebox.showinfo("Uninstall",
                                        f"{app_name} has been uninstalled. Reclaimed space: {self.format_size(reclaimed_space)}")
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

def create_updater_frame(root):
    updater_frame = tk.Frame(root, bg="#28282B")
    updater_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label= tk.Label(updater_frame, text="Updater", font=("New York", 70),fg = "#756AB6", bg = "#28282B",bd=10, )
    main_label.place(x=175, y=50)
    info_label1 = tk.Label(updater_frame, text="Ensure your system's safety and security by staying on top of, ", font=("New York", 20,"bold"),fg = "#AC87C5", bg = "#28282B",)
    info_label1.place(x=200, y=145)
    info_label2 = tk.Label(updater_frame, text="software updates , keep your digital fortress fortified.", font=("New York", 20,"bold"),fg = "#AC87C5", bg = "#28282B")
    info_label2.place(x=200, y=177)
    
    def cmd1():
        check_for_update()  # Execute the check_for_update function from part 2 when the button is clicked

    # Button creation function integrated
    def bttn(x, y, img1, img2, cmd):
        image_a = ImageTk.PhotoImage(Image.open(img1))
        image_b = ImageTk.PhotoImage(Image.open(img2)) 
        def on_enter(e):
            mybtn.config(image=image_b)  # Change the button image
            mybtn.focus_set()  # Set focus to the button

        def on_leave(e):
            mybtn.config(image=image_a)  # Change the button image back to default

        def on_click(e):
            cmd()  # Execute the command associated with the button     
        mybtn = Button(updater_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=1, command=cmd, relief=FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.bind('<Button-1>', on_click)  
        mybtn.place(x=x, y=y)
        mybtn.focus_set()

    # Call to create button
    bttn(270,550, r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group1(updater).png", r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group2(updater).png", cmd1)
    
    prime_image=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/prime.png")
    prime_image_label = tk.Label(updater_frame, image=prime_image,bg="#28282B")
    prime_image_label.photo=prime_image # To prevent garbage collection
    prime_image_label.place(x=190, y=250)
    prime_image_label1 = tk.Label(updater_frame, text="Streamline your software updates", font=("Gotham",18),fg = "#A95C68", bg = "#28282B")
    prime_image_label1.place(x=270, y=260)
    prime_image_label2 = tk.Label(updater_frame, text="Update your system software, keeping your system", font=("Arial",14),fg = "#FFE5E5", bg = "#28282B")
    prime_image_label2.place(x=270, y=290)
    prime_image_label3 = tk.Label(updater_frame, text="running smoothly and protected against potential vulnerabilities. ", font=("Arial",14),fg = "#FFE5E5", bg = "#28282B")
    prime_image_label3.place(x=270, y=310)
    
    care_image=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/care.png")
    care_image_label = tk.Label(updater_frame, image=care_image,bg="#28282B")
    care_image_label.photo=care_image # To prevent garbage collection
    care_image_label.place(x=190, y=370)
    care_image_label1 = tk.Label(updater_frame, text="Steer clear of system errors", font=("Gotham",18),fg = "#A95C68", bg = "#28282B")
    care_image_label1.place(x=270, y=380)
    care_image_label2 = tk.Label(updater_frame, text="Stay clear of broken files and malware by updating your os,", font=("Arial",14),fg = "#FFE5E5", bg = "#28282B")
    care_image_label2.place(x=270, y=410)
    care_image_label3 = tk.Label(updater_frame, text="ensuring your digital space remains secure and glitch-free.", font=("Arial",14),fg = "#FFE5E5", bg = "#28282B")
    care_image_label3.place(x=270, y=430)
    
    snake_image=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/Main_home_image/Updater.png")
    snake_image_label = tk.Label(updater_frame, image=snake_image,bg="#28282B")
    snake_image_label.photo=snake_image # To prevent garbage collection
    snake_image_label.place(x=760, y=0)

    
    return updater_frame


def create_extensions_frame(root):
    def get_safari_extensions():
        # AppleScript to get the list of installed Safari extensions from preferences
        script = """
        tell application "System Events"
            tell process "Safari"
                set extensionList to {}
                click menu item "Preferences…" of menu "Safari" of menu bar 1
                delay 1
                click button "Extensions" of toolbar 1 of window 1
                delay 1
                set extTable to table 1 of scroll area 1 of window 1
                set extRows to rows of extTable
                repeat with extRow in extRows
                    set extName to value of static text 1 of extRow
                    set extensionList to extensionList & extName
                end repeat
                click button "Done" of window 1
                return extensionList
            end tell
        end tell
        """
        # Execute AppleScript
        output = subprocess.run(['osascript', '-e', script], capture_output=True, text=True)
        
        if output.returncode == 0:
            extensions = output.stdout.strip().split(", ")
            return extensions
        else:
            print("Error:", output.stderr)
            return None

    extensions_frame = tk.Frame(root, bg="#28282B")
    extensions_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label= tk.Label(extensions_frame, text="Extensions", font=("New York", 70),fg = "#DBDFAA", bg = "#28282B",bd=10, )
    main_label.place(x=175, y=50)
    info_label1 = tk.Label(extensions_frame, text="Effortlessly orchestrate your space and", font=("New York", 20,"bold"),fg = "#3FBEE0", bg = "#28282B",)
    info_label1.place(x=200, y=145)
    info_label2 = tk.Label(extensions_frame, text="control your installed web and app extensions.", font=("New York", 20,"bold"),fg = "#3FBEE0", bg = "#28282B")
    info_label2.place(x=200, y=177)
    
    def cmd1():
        extensions = get_safari_extensions()
        if extensions:
            print("Installed Safari Extensions:")
            for extension in extensions:
                print("-", extension)
        else:
            print("Failed to retrieve Safari extensions.")
    
    # Button creation function integrated
    def bttn(x, y, img1, img2, cmd):
        image_a = ImageTk.PhotoImage(Image.open(img1))
        image_b = ImageTk.PhotoImage(Image.open(img2)) 
        def on_enter(e):
            mybtn.config(image=image_b)  # Change the button image
            mybtn.focus_set()  # Set focus to the button

        def on_leave(e):
            mybtn.config(image=image_a)  # Change the button image back to default

        def on_click(e):
            cmd()  # Execute the command associated with the button      
        mybtn = Button(extensions_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=1, command=cmd, relief=FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.bind('<Button-1>', on_click)
        mybtn.place(x=x, y=y)
        mybtn.focus_set()
    
    # Call to create button
    bttn(270,550, r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group1(extensions).png", r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group2(extensions).png", cmd1)
    
    puzz_image=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/puzzle.png")
    puzz_image_label = tk.Label(extensions_frame, image=puzz_image,bg="#28282B")
    puzz_image_label.photo=puzz_image # To prevent garbage collection
    puzz_image_label.place(x=190, y=250)
    puzz_image_label1 = tk.Label(extensions_frame, text="Monitor installed browser extensions", font=("Gotham",18),fg = "#7393B3", bg = "#28282B")
    puzz_image_label1.place(x=270, y=260)
    puzz_image_label2 = tk.Label(extensions_frame, text="Effortlessly oversee all web extensions installed on ", font=("Arial",14),fg = "#E9DAC4", bg = "#28282B")
    puzz_image_label2.place(x=270, y=290)
    puzz_image_label3 = tk.Label(extensions_frame, text="the system for an optimized browsing experience.", font=("Arial",14),fg = "#E9DAC4", bg = "#28282B")
    puzz_image_label3.place(x=270, y=310)
    
    arm_image=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/arm.png")
    arm_image_label = tk.Label(extensions_frame, image=arm_image,bg="#28282B")
    arm_image_label.photo=arm_image # To prevent garbage collection
    arm_image_label.place(x=190, y=370)
    arm_image_label1 = tk.Label(extensions_frame, text="Mange web extensions at once", font=("Gotham",18),fg = "#7393B3", bg = "#28282B")
    arm_image_label1.place(x=270, y=380)
    arm_image_label2 = tk.Label(extensions_frame, text="Choose to delete the extensions", font=("Arial",14),fg = "#E9DAC4", bg = "#28282B")
    arm_image_label2.place(x=270, y=410)
    arm_image_label3 = tk.Label(extensions_frame, text="you find useful .", font=("Arial",14),fg = "#E9DAC4", bg = "#28282B")
    arm_image_label3.place(x=270, y=430)
    
    dog_image = PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/Main_home_image/extension.png")
    dog_image_label = tk.Label(extensions_frame, image=dog_image,bg="#28282B")
    dog_image_label.photo=dog_image # To prevent garbage collection
    dog_image_label.place(x=630, y=0)
    
    return extensions_frame

def convert_size(size_bytes):
    # Convert bytes to MB or GB as necessary
    if size_bytes >= 1024 * 1024 * 1024:  # GB
        return f"{size_bytes / (1024 * 1024 * 1024):.2f} GB"
    elif size_bytes >= 1024 * 1024:  # MB
        return f"{size_bytes / (1024 * 1024):.2f} MB"
    else:  # Bytes
        return f"{size_bytes} bytes"

def find_large_files(directory, min_size):
    large_files = []
    for file in glob.glob(os.path.join(directory, '**'), recursive=True):
        if os.path.isfile(file) and os.path.getsize(file) > min_size:
            large_files.append((file, os.path.getsize(file)))
    return large_files

def delete_selected_files(selected_files):
    total_space_deleted = 0
    for file_path in selected_files:
        try:
            file_size = os.path.getsize(file_path)
            total_space_deleted += file_size
            os.remove(file_path)
            print(f"Deleted: {file_path}")
        except Exception as e:
            print(f"Error deleting {file_path}: {e}")
    messagebox.showinfo("Deletion Complete", f"Selected files have been permanently deleted. Total space deleted: {convert_size(total_space_deleted)}.")

def create_large_files_frame(root):

    large_files_frame = tk.Frame(root, bg="#28282B")
    large_files_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label = tk.Label(large_files_frame, text="Large Files", font=("New York", 70), fg="#607274", bg="#28282B", bd=10)
    main_label.place(x=175, y=50)
    info_label1 = tk.Label(large_files_frame, text="Locate and remove large files you did not", font=("New York", 20, "bold"), fg="#DED0B6", bg="#28282B")
    info_label1.place(x=200, y=145)
    info_label2 = tk.Label(large_files_frame, text="open for months.", font=("New York", 20, "bold"), fg="#DED0B6", bg="#28282B")
    info_label2.place(x=200, y=177)

    def cmd1():
        import os
        import glob
        import tkinter as tk
        from tkinter import messagebox

        def convert_size(size_bytes):
            # Convert bytes to MB or GB as necessary
            if size_bytes >= 1024 * 1024 * 1024:  # GB
                return f"{size_bytes / (1024 * 1024 * 1024):.2f} GB"
            elif size_bytes >= 1024 * 1024:  # MB
                return f"{size_bytes / (1024 * 1024):.2f} MB"
            else:  # Bytes
                return f"{size_bytes} bytes"

        def find_large_files(directory, min_size):
            large_files = []
            for file in glob.glob(os.path.join(directory, '**'), recursive=True):
                if os.path.isfile(file) and os.path.getsize(file) > min_size:
                    large_files.append((file, os.path.getsize(file)))
            return large_files

        def delete_selected_files(selected_files):
            total_space_deleted = 0
            for file_path in selected_files:
                try:
                    file_size = os.path.getsize(file_path)
                    total_space_deleted += file_size
                    os.remove(file_path)
                    print(f"Deleted: {file_path}")
                except Exception as e:
                    print(f"Error deleting {file_path}: {e}")
            messagebox.showinfo("Deletion Complete", f"Selected files have been permanently deleted. Total space deleted: {convert_size(total_space_deleted)}.")

        # Specify the directories to search through
        directories = ['/Users/samuelsaturn/Downloads', '/Users/samuelsaturn/Desktop', '/Users/samuelsaturn/Documents']
        # Minimum file size in bytes
        min_file_size = 500 * 1024 * 1024  # 500 MB

        # Create the main window
        root = tk.Tk()
        root.title("Large File Deletion Tool")

        # Create a frame to hold the file list and checkboxes
        frame = tk.Frame(root)
        frame.pack(padx=10, pady=10)

        # Find large files
        large_files = []
        for directory in directories:
            large_files.extend(find_large_files(directory, min_file_size))

        # Function to delete selected files
        def delete_files():
            if not selected_files:
                messagebox.showwarning("No Files Selected", "Please select at least one file to delete.")
                return
            confirm = messagebox.askyesno("Confirmation", "Are you sure you want to permanently delete the selected files?")
            if confirm:
                delete_selected_files(selected_files)
                # Destroy the frame containing the list of checkboxes
                frame.destroy()

        # Create variables to track checkbox states
        selected_files = []

        # Function to update selected files list
        def update_selected_files(file_path):
            if file_path in selected_files:
                selected_files.remove(file_path)
            else:
                selected_files.append(file_path)

        # Create checkboxes for each large file
        for file_path, file_size in large_files:
            checkbox_var = tk.BooleanVar()
            checkbox = tk.Checkbutton(frame, text=os.path.basename(file_path) + f" ({convert_size(file_size)})", variable=checkbox_var, command=lambda file_path=file_path: update_selected_files(file_path))
            checkbox.grid(sticky="w")

        # Create delete button
        delete_button = tk.Button(root, text="Delete Selected Files", command=delete_files)
        delete_button.pack(pady=10)

        root.mainloop()

    def bttn(x, y, img1, img2, cmd):
        image_a = ImageTk.PhotoImage(Image.open(img1))
        image_b = ImageTk.PhotoImage(Image.open(img2))
        def on_enter(e):
            mybtn.config(image=image_b)  # Change the button image
            mybtn.focus_set()  # Set focus to the button

        def on_leave(e):
            mybtn.config(image=image_a)  # Change the button image back to default

        def on_click(e):
            cmd()  # Execute the command associated with the button
        mybtn = tk.Button(large_files_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=1, command=cmd, relief=tk.FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.bind('<Button-1>', on_click)
        mybtn.place(x=x, y=y)
        mybtn.focus_set()

    # Call to create button
    bttn(270, 550, r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group1(large_files).png", r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group2(large_files).png", cmd1)

    burj_image = ImageTk.PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/burj.png")
    burj_image_label = tk.Label(large_files_frame, image=burj_image, bg="#28282B")
    burj_image_label.photo = burj_image  # To prevent garbage collection
    burj_image_label.place(x=190, y=250)
    burj_image_label1 = tk.Label(large_files_frame, text="Finds your file graveyards", font=("Gotham", 18), fg="#7D7463", bg="#28282B")
    burj_image_label1.place(x=270, y=260)
    burj_image_label2 = tk.Label(large_files_frame, text="Lets you easily identify numerous forgotten items to", font=("Arial", 14), fg="white", bg="#28282B")
    burj_image_label2.place(x=270, y=290)
    burj_image_label3 = tk.Label(large_files_frame, text="decide on getting rid of them.", font=("Arial", 14), fg="white", bg="#28282B")
    burj_image_label3.place(x=270, y=310)

    whale_image = ImageTk.PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/whale_fin.png")
    whale_image_label = tk.Label(large_files_frame, image=whale_image, bg="#28282B")
    whale_image_label.photo = whale_image  # To prevent garbage collection
    whale_image_label.place(x=190, y=370)
    whale_image_label1 = tk.Label(large_files_frame, text="Easily sorts through your files", font=("Gotham", 18), fg="#7D7463", bg="#28282B")
    whale_image_label1.place(x=270, y=380)
    whale_image_label2 = tk.Label(large_files_frame, text="Offers simple and handy filters to review and ", font=("Arial", 14), fg="white", bg="#28282B")
    whale_image_label2.place(x=270, y=410)
    whale_image_label3 = tk.Label(large_files_frame, text="remove unneeded files quickly.", font=("Arial", 14), fg="white", bg="#28282B")
    whale_image_label3.place(x=270, y=430)

    elephant_image = ImageTk.PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/Main_home_image/LargeFiles.png")
    elephant_image_label = tk.Label(large_files_frame, image=elephant_image, bg="#28282B")
    elephant_image_label.photo = elephant_image  # To prevent garbage collection
    elephant_image_label.place(x=600, y=60)

    return large_files_frame

def create_system_space_frame(root):
    file_space_frame = tk.Frame(root, bg="#28282B")
    file_space_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label = tk.Label(file_space_frame, text="System info", font=("New York", 70), fg="#B06161", bg="#28282B", bd=10)
    main_label.place(x=175, y=50)
    info_label1 = tk.Label(file_space_frame, text="Dive deep into your device system info - , ", font=("New York", 20, "bold"), fg="#A87C7C", bg="#28282B")
    info_label1.place(x=200, y=145)
    info_label2 = tk.Label(file_space_frame, text="know your system in and out.", font=("New York", 20, "bold"), fg="#A87C7C", bg="#28282B")
    info_label2.place(x=200, y=177)

    def cmd1():
         if os.name == 'posix':  # macOS
            applescript = '''
                tell application "Terminal"
                    activate
                    delay 0.5
                    do script "neofetch"
                    delay 0.5
                    set position of front window to {400, 200}  -- Adjust coordinates as needed
                end tell
            '''
            subprocess.run(['osascript', '-e', applescript])
        

    def bttn(x, y, img1, img2, cmd):
        image_a = ImageTk.PhotoImage(Image.open(img1))
        image_b = ImageTk.PhotoImage(Image.open(img2))

        def on_enter(e):
            mybtn.config(image=image_b)
            mybtn.focus_set()

        def on_leave(e):
            mybtn.config(image=image_a)

        def on_click(e):
            cmd()

        mybtn = Button(file_space_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=1, command=cmd, relief=FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.bind('<Button-1>', lambda e: on_click(e))
        mybtn.place(x=x, y=y)
        mybtn.focus_set()

    bttn(270, 550, r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group1(file_space).png",
         r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group2(file_space).png", cmd1)

    brain_image = Image.open(r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/brain.png")
    brain_image = ImageTk.PhotoImage(brain_image)
    brain_image_label = tk.Label(file_space_frame, image=brain_image, bg="#28282B")
    brain_image_label.photo = brain_image
    brain_image_label.place(x=190, y=250)
    brain_image_label1 = tk.Label(file_space_frame, text="Provides in-depth system overview", font=("Gotham", 18),
                                  fg="#43766C", bg="#28282B")
    brain_image_label1.place(x=270, y=260)
    brain_image_label2 = tk.Label(file_space_frame, text="Gain comprehensive insights into your system's information ,",
                                  font=("Arial", 14), fg="#9FE2BF", bg="#28282B")
    brain_image_label2.place(x=270, y=290)
    brain_image_label3 = tk.Label(file_space_frame, text="know all the specifications of your device.", font=("Arial", 14),
                                  fg="#9FE2BF", bg="#28282B")
    brain_image_label3.place(x=270, y=310)

    mem_image = Image.open(r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/mem.png")
    mem_image = ImageTk.PhotoImage(mem_image)
    mem_image_label = tk.Label(file_space_frame, image=mem_image, bg="#28282B")
    mem_image_label.photo = mem_image
    mem_image_label.place(x=190, y=370)
    mem_image_label1 = tk.Label(file_space_frame, text="Know your crucial system info", font=("Gotham", 18),
                                fg="#43766C", bg="#28282B")
    mem_image_label1.place(x=270, y=380)
    mem_image_label2 = tk.Label(file_space_frame, text="Knowing the correct system info can help ", font=("Arial", 14),
                                fg="#9FE2BF", bg="#28282B")
    mem_image_label2.place(x=270, y=410)
    mem_image_label3 = tk.Label(file_space_frame, text="in all the digital work the user does.", font=("Arial", 14),
                                fg="#9FE2BF", bg="#28282B")
    mem_image_label3.place(x=270, y=430)

    lion_image = Image.open(r"/Users/samuelsaturn/Documents/PYTHON/pyimg/Main_home_image/FileSpace.png")
    lion_image = ImageTk.PhotoImage(lion_image)
    lion_image_label = tk.Label(file_space_frame, image=lion_image, bg="#28282B")
    lion_image_label.photo = lion_image
    lion_image_label.place(x=750, y=0)

    return file_space_frame

def create_cloud_frame(root):
    cloud_frame = tk.Frame(root, bg="#28282B")
    cloud_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label = tk.Label(cloud_frame, text="Cloud", font=("New York", 70),fg = "#553C8B", bg = "#28282B",bd=10, )
    main_label.place(x=175, y=50)
    info_label1 = tk.Label(cloud_frame, text="Effortlessly oversee and regulate your cloud ", font=("New York", 20,"bold"),fg = "#E36387", bg = "#28282B",)
    info_label1.place(x=200, y=145)
    info_label2 = tk.Label(cloud_frame, text="storage solutions with ease.", font=("New York", 20,"bold"),fg = "#E36387", bg = "#28282B")
    info_label2.place(x=200, y=177)
    
    def cmd1():
        print('Button 1 clicked')
        # Insert Code Part 2 here
        import os
        import tkinter as tk
        from tkinter import filedialog, messagebox
        from pydrive.auth import GoogleAuth
        from pydrive.drive import GoogleDrive
        from pydrive.settings import InvalidConfigError

        # Function to authenticate Google Drive
        def authenticate_drive(client_secrets_path):
            try:
                gauth = GoogleAuth()
                gauth.LoadClientConfigFile(client_secrets_path)
                gauth.LocalWebserverAuth()
                drive = GoogleDrive(gauth)
                return drive
            except InvalidConfigError as e:
                messagebox.showerror("Error", f"Invalid client secrets file: {e}")
                return None

        # Function to upload file to Google Drive
        def upload_to_drive(file_path, drive):
            try:
                file_name = os.path.basename(file_path)
                file_size = os.path.getsize(file_path)
                file = drive.CreateFile({'title': file_name})
                file.SetContentFile(file_path)
                file.Upload()
                return file['id'], file_size
            except Exception as e:
                messagebox.showerror("Error", f"Error uploading file: {e}")
                return None, None

        # Function to handle file selection and upload
        def upload_files():
            file_paths = filedialog.askopenfilenames()
            if file_paths:
                drive = authenticate_drive(client_secrets_path)
                if drive:
                    total_size = 0
                    successful_uploads = 0
                    for file_path in file_paths:
                        file_id, file_size = upload_to_drive(file_path, drive)
                        if file_id:
                            total_size += file_size
                            successful_uploads += 1
                    if successful_uploads > 0:
                        size_str = format_size(total_size)
                        messagebox.showinfo("Success", f"{successful_uploads} files uploaded successfully!\nTotal Size: {size_str}")
                    else:
                        messagebox.showerror("Error", "File upload failed for all selected files.")
                else:
                    messagebox.showerror("Error", "Failed to authenticate with Google Drive.")
            else:
                messagebox.showwarning("Warning", "No files selected.")

        # Function to format file size
        def format_size(size):
            if size < 1024:
                return f"{size} bytes"
            elif size < 1024 * 1024:
                return f"{size / 1024:.2f} KB"
            elif size < 1024 * 1024 * 1024:
                return f"{size / (1024 * 1024):.2f} MB"
            else:
                return f"{size / (1024 * 1024 * 1024):.2f} GB"

        # Specify the path to your client secrets file here
        client_secrets_path = r"/Users/samuelsaturn/Documents/PYTHON/client_secret_731368551826-mf2tk633k9kledstkig1qrs657t2suc3.apps.googleusercontent.com.json"

        # Create Tkinter window
        root = tk.Tk()
        root.withdraw()  # Hide the main window

        # Upload files
        upload_files()
    
    # Button creation function integrated
    def bttn(x, y, img1, img2, cmd):
        image_a = ImageTk.PhotoImage(Image.open(img1))
        image_b = ImageTk.PhotoImage(Image.open(img2)) 
        def on_enter(e):
            mybtn.config(image=image_b)  # Change the button image
            mybtn.focus_set()  # Set focus to the button

        def on_leave(e):
            mybtn.config(image=image_a)  # Change the button image back to default

        def on_click(e):
            cmd()  # Execute the command associated with the button     
        mybtn = Button(cloud_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=1, command=cmd, relief=FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.bind('<Button-1>', on_click)
        mybtn.place(x=x, y=y)
        mybtn.focus_set()
    
    # Call to create button
    bttn(270,550, r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group1(cloud).png", r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group2(cloud).png", cmd1)
     
    cloud_image=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/connect_cloud.png")
    cloud_image_label = tk.Label(cloud_frame, image=cloud_image,bg="#28282B")
    cloud_image_label.photo=cloud_image # To prevent garbage collection
    cloud_image_label.place(x=190, y=250)
    cloud_image_label1 = tk.Label(cloud_frame, text="Keep track of all cloud accounts", font=("Gotham",18),fg = "#492E87", bg = "#28282B")
    cloud_image_label1.place(x=270, y=260)
    cloud_image_label2 = tk.Label(cloud_frame, text="Back up files across the various cloud ", font=("Arial",14),fg = "#9A86A4", bg = "#28282B")
    cloud_image_label2.place(x=270, y=290)
    cloud_image_label3 = tk.Label(cloud_frame, text="storage accounts used by the user.", font=("Arial",14),fg = "#9A86A4", bg = "#28282B")
    cloud_image_label3.place(x=270, y=310)
    
    like_cloud=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/like_cloud.png")
    like_cloud_label = tk.Label(cloud_frame, image=like_cloud,bg="#28282B")
    like_cloud_label.photo=like_cloud # To prevent garbage collection
    like_cloud_label.place(x=190, y=370)
    like_cloud_label1 = tk.Label(cloud_frame, text="Safeguard important files", font=("Gotham",18),fg = "#492E87", bg = "#28282B")
    like_cloud_label1.place(x=270, y=380)
    like_cloud_label2 = tk.Label(cloud_frame, text="Back up the files you deem precious or for", font=("Arial",14),fg = "#9A86A4", bg = "#28282B")
    like_cloud_label2.place(x=270, y=410)
    like_cloud_label3 = tk.Label(cloud_frame, text="a later use in the cloud for safety.", font=("Arial",14),fg = "#9A86A4", bg = "#28282B")
    like_cloud_label3.place(x=270, y=430)
    
    eagle_image=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/Main_home_image/Cloud.png")
    eagle_image_label = tk.Label(cloud_frame, image=eagle_image,bg="#28282B")
    eagle_image_label.photo=eagle_image # To prevent garbage collection
    eagle_image_label.place(x=640, y=60)
    
    return cloud_frame

# Code Part 2
def authenticate_drive(client_secrets_path):
    try:
        gauth = GoogleAuth()
        gauth.LoadClientConfigFile(client_secrets_path)
        gauth.LocalWebserverAuth()
        drive = GoogleDrive(gauth)
        return drive
    except InvalidConfigError as e:
        messagebox.showerror("Error", f"Invalid client secrets file: {e}")
        return None

def upload_to_drive(file_path, drive):
    try:
        file_name = os.path.basename(file_path)
        file_size = os.path.getsize(file_path)
        file = drive.CreateFile({'title': file_name})
        file.SetContentFile(file_path)
        file.Upload()
        return file['id'], file_size
    except Exception as e:
        messagebox.showerror("Error", f"Error uploading file: {e}")
        return None, None

def upload_files():
    file_paths = filedialog.askopenfilenames()
    if file_paths:
        drive = authenticate_drive(client_secrets_path)
        if drive:
            total_size = 0
            successful_uploads = 0
            for file_path in file_paths:
                file_id, file_size = upload_to_drive(file_path, drive)
                if file_id:
                    total_size += file_size
                    successful_uploads += 1
            if successful_uploads > 0:
                size_str = format_size(total_size)
                messagebox.showinfo("Success", f"{successful_uploads} files uploaded successfully!\nTotal Size: {size_str}")
            else:
                messagebox.showerror("Error", "File upload failed for all selected files.")
        else:
            messagebox.showerror("Error", "Failed to authenticate with Google Drive.")
    else:
        messagebox.showwarning("Warning", "No files selected.")

def format_size(size):
    if size < 1024:
        return f"{size} bytes"
    elif size < 1024 * 1024:
        return f"{size / 1024:.2f} KB"
    elif size < 1024 * 1024 * 1024:
        return f"{size / (1024 * 1024):.2f} MB"
    else:
        return f"{size / (1024 * 1024 * 1024):.2f} GB"

client_secrets_path = r"/Users/samuelsaturn/Documents/PYTHON/client_secret_731368551826-mf2tk633k9kledstkig1qrs657t2suc3.apps.googleusercontent.com.json"



child_window = None

def create_child_window(root):
    child_window = tk.Toplevel(root)
    child_window.geometry("237x649+-50+70")
    child_window.overrideredirect(True)

    canvas = tk.Canvas(child_window, width=237, height=649, highlightthickness=0)
    canvas.pack(fill=tk.BOTH, expand=True)

    create_vertical_gradient_rectangle(canvas, 0, 0, 237, 649, "#928DAB","#1F1C2C")

    child_window.bind("<B1-Motion>", lambda event: child_window.geometry("237x649+-50+70"))

    tk.Label(child_window).pack()
    
    button_labels = ["System Junk", "   Trash Bin", "     Security", "Maintenance", "  Uninstaller",
                     "    Updater", "Extensions", "System info", "Large Files", "       Cloud"]

    icon_filenames = [r"/Users/samuelsaturn/Documents/PYTHON/pyimg/child_window_icons/system-junk.png",
                  r"/Users/samuelsaturn/Documents/PYTHON/pyimg/child_window_icons/trash-bin.png",
                  r"/Users/samuelsaturn/Documents/PYTHON/pyimg/child_window_icons/security.png",
                  r"/Users/samuelsaturn/Documents/PYTHON/pyimg/child_window_icons/maintenance.png",
                  r"/Users/samuelsaturn/Documents/PYTHON/pyimg/child_window_icons/uninstaller.png",
                  r"/Users/samuelsaturn/Documents/PYTHON/pyimg/child_window_icons/updater.png",
                  r"/Users/samuelsaturn/Documents/PYTHON/pyimg/child_window_icons/extensions.png",
                  r"/Users/samuelsaturn/Documents/PYTHON/pyimg/child_window_icons/file-space.png",
                  r"/Users/samuelsaturn/Documents/PYTHON/pyimg/child_window_icons/large-files.png",
                  r"/Users/samuelsaturn/Documents/PYTHON/pyimg/child_window_icons/cloud.png"]

    child_buttons = []  # Store Button objects
    button_images = []  # Store PhotoImage objects
    icon_sizes = [(26, 26), (30, 30), (30, 30), (30, 30), (30, 30),
                  (30, 30), (30, 30), (30, 30), (30, 30), (35, 35)]

    for i, (label, icon_filename, icon_size) in enumerate(zip(button_labels, icon_filenames, icon_sizes)):
        resized_image = resize_image(icon_filename, icon_size)

        button_images.append(resized_image)  # Store the PhotoImage object
        button = tk.Button(child_window, text=label, image=resized_image, compound=tk.LEFT,
                           fg="#0047AB", font=("Arial", 12,),
                           relief=tk.FLAT, highlightthickness=0, overrelief=tk.RAISED,
                           padx=10, pady=5, bd=0, width=180, height=40)
        button.pack(fill=tk.X)
        button.place(x=20, y=50 + i * 55)
        child_buttons.append(button)

        # Bind events for hover effects and click behavior
        button.bind("<Enter>", lambda event, button=button: on_enter(event, button))
        button.bind("<Leave>", lambda event, button=button: on_leave(event, button))
        button.bind("<Button-1>", lambda event, button=button, buttons_list=child_buttons: on_button_click(button, buttons_list))

    # Ensure that the PhotoImage objects are not garbage collected
    child_window.image_list = button_images

    return child_window

def update_child_window_position(event):
    child_x = root.winfo_x()
    child_y = root.winfo_y()
    child_window.geometry(f"237x649+{child_x-50}+{child_y+70}")
    child_window.lift()

root = tk.Tk()
root.title("SHREDIO-dump-the-junk")
root.geometry("1280x720+{}+{}".format(root.winfo_screenwidth() // 2 - 640, root.winfo_screenheight() // 2 - 360))
root.resizable(False, False)

create_system_junk_frame(root)

main_logo =  PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/Shredio.png")
main_logo_label = tk.Label(root, image=main_logo)
main_texture = PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/textures/texture 4.png")
main_texture_label = tk.Label(root, image=main_texture)
main_welcome = PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/textures/welcome_image.png")
main_trash_pick = PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/textures/trash_pick.png")
main_trash_pick_label = tk.Label(root, image=main_trash_pick)
main_left_arrow = PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/textures/arrow_left.png")
main_left_arrow_label = tk.Label(root, image=main_left_arrow)
main_right_arrow = PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/textures/arrow_right.png")
main_right_arrow_label = tk.Label(root, image=main_right_arrow)
main_prompt=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/textures/prompt.png")
main_prompt_label = tk.Label(root, image=main_prompt)
main_blob=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/textures/blob.png")
main_blob_label = tk.Label(root, image=main_blob)
main_blob_arrow=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/textures/blob_lines.png")
main_blob_arrow_label = tk.Label(root, image=main_blob_arrow)

main_canvas = tk.Canvas(root, width=1280, height=720, highlightthickness=0)
main_canvas.pack(fill=tk.BOTH, expand=True)

create_smooth_horizontal_gradient_rectangle(main_canvas, 0, 0, 1280, 720, "#9795EF", "#F9C5D1")

scaled_texture = main_texture.subsample(main_texture.width() // 1280, main_texture.height() // 720)
main_texture_id=main_canvas.create_image(640, 360,image=scaled_texture)
main_logo_id=main_canvas.create_image(660, 260, image=main_logo)
main_welcome_id=main_canvas.create_image(660, 180, image=main_welcome)
main_trash_pick_id=main_canvas.create_image(1100, 500, image=main_trash_pick)
main_left_arrow_id=main_canvas.create_image(270, 70, image=main_left_arrow)
main_right_arrow_id=main_canvas.create_image(1200, 300, image=main_right_arrow)
main_prompt_id=main_canvas.create_image(320, 450, image=main_prompt)
main_blob_id=main_canvas.create_image(330, 510, image=main_blob)
main_blob_arrow_id=main_canvas.create_image(360, 620, image=main_blob_arrow)

child_window = create_child_window(root)
root.bind("<Configure>", lambda event: root.after(10, update_child_window_position, event))
root.mainloop()