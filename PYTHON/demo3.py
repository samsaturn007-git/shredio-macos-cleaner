import shutil
import tkinter as tk

import os
import sys
import re
import site
import getpass
import tempfile
from tkinter import *
from tkinter import Button, FLAT, Checkbutton, IntVar
from PIL import Image, ImageTk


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



def on_button_click(button, buttons_list):
    for btn in buttons_list:
        btn.config(relief=tk.RAISED, bd=1)  # Reset relief and border for all buttons
        
    if button.cget('bg')=='black':
        button.config(bg="black")
    else:
        button.config(bg='black')
        

    button.config(relief=tk.SUNKEN, bd=3)  # Set the clicked button's relief and border
    
    for btn in buttons_list:
        if btn != button:
            btn.config(borderwidth=0, highlightthickness=0)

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
    elif button["text"] == "File Space":
        file_space_frame = create_file_space_frame(root)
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
    system_junk_frame = tk.Frame(root, bg="black")
    system_junk_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label = tk.Label(system_junk_frame, text="System Junk", font=("New York", 70), fg="#FB4570", bg="black", bd=10)
    main_label.place(x=175, y=40)
    info_label1 = tk.Label(system_junk_frame, text="Sweep away the digital dust, amp up performance,", font=("New York", 20, "bold"), fg="#EF7C8E", bg="black")
    info_label1.place(x=190, y=160)
    info_label2 = tk.Label(system_junk_frame, text="and reclaim that precious free space!!", font=("New York", 20, "bold"), fg="#EF7C8E", bg="black")
    info_label2.place(x=190, y=195)  

    def cmd1():
        print('Button 1 clicked')
        new_frame = create_system_junk_functional_frame(system_junk_frame)
    
    # List of directories to exclude from deletion
    EXCLUDE_DIRECTORIES = [
        sys.prefix,  # Python installation directory
        site.getsitepackages()[0],  # Global site-packages directory
        site.getusersitepackages(),  # User site-packages directory
        os.path.expanduser("~/.vscode"),
        os.path.expanduser("~/AppData/Roaming/Code"),
        os.path.expanduser("~/AppData/Roaming/Google/Chrome/User Data/Default/Cache"),
        os.path.expanduser("~/AppData/Roaming/Google/Chrome/User Data/Default/Service Worker/CacheStorage"),
        os.path.expanduser("~/AppData/Roaming/Google/Chrome/User Data/Default/Service Worker/ScriptCache"),
        os.path.expanduser("~/AppData/Local/Google/Chrome/User Data/Default/Extensions")
    ]
    
    EXCLUDE_EXTENSIONS = [
        ".crx"
    ]
    
    # Directories to be searched for temporary files
    temp_directories = [
        r"c:\Windows\Temp",
        r"c:\%USERPROFILE%\AppData\Local\Temp",
        r"c:\%USERPROFILE%\AppData\Local\Logs",
        r"C:\Users\<username>\Downloads",
        r"C:\Users\<username>\Desktop"
    ]

    # List of file extensions to be removed
    extensions = [
        '.log',
        '.cache',
        '.tmp',
        '.dmg',
        '.pkg'
    ]
    
    for directory in temp_directories:
        for dirpath, dirnames, filenames in os.walk(os.path.expanduser(directory)):
            for filename in filenames:
                # Check if the file extension is in the list of extensions to be removed
                if os.path.splitext(filename)[1].lower() in extensions:
                    filepath = os.path.join(dirpath, filename)
                    try:
                        if os.path.isfile(filepath):
                            os.remove(filepath)
                        elif os.path.isdir(filepath):
                            shutil.rmtree(filepath)
                        print(f"Removed {filepath}")
                    except Exception as e:
                        print(f"Error deleting {filepath}: {e}")
                        
    # Remove screenshots from desktop
    if directory == '~/Desktop':
        desktop_path = os.path.expanduser(directory)  # expand ~ to home directory
        screenshot_files = [f for f in os.listdir(desktop_path) if f.startswith('Screenshot')]
        for file in screenshot_files:
            filepath = os.path.join(desktop_path, file)
            try:
                os.remove(filepath)
                print(f"Removed {filepath}")
            except Exception as e:
                print(f"Error deleting {filepath}: {e}")
    
    def delete_files_in_directory(directory):
        for root, dirs, files in os.walk(directory):
            for file in files:
                file_path = os.path.join(root, file)
                # Check if the file is in an excluded directory
                if any(exclude_dir in file_path for exclude_dir in EXCLUDE_DIRECTORIES):
                    print(f"Skipping file in excluded directory: {file_path}")
                    continue
                try:
                    os.remove(file_path)
                except PermissionError as e:
                    print(f"PermissionError: {e} - Skipping file: {file_path}")
            for dir in dirs:
                dir_path = os.path.join(root, dir)
                try:
                    shutil.rmtree(dir_path)
                except FileNotFoundError:
                    pass
                       
    def create_system_junk_endscreen_frame(parent_frame):
        new_frame = tk.Frame(parent_frame, bg="black")
        new_frame.place(x=0, y=0, relwidth=1, relheight=1)
        
         
        # Calculate the total size of deleted files in megabytes
    
        canvas = tk.Canvas(new_frame, bg="white")
        canvas.pack(side="left", fill="both", expand=True)
        
        return new_frame
        
    def delete_files():
       
        new_frame = create_system_junk_endscreen_frame(system_junk_frame)
        
    # Delete temporary files
        temp_dir = tempfile.gettempdir()
        delete_files_in_directory(temp_dir)
        
        for directory in temp_directories:
            for dirpath, dirnames, filenames in os.walk(os.path.expanduser(directory)):
                for filename in filenames:
                    if os.path.splitext(filename)[1].lower() in extensions:
                        filepath = os.path.join(dirpath, filename)
                        try:
                            if os.path.isfile(filepath):
                                os.remove(filepath)
                                print(f"Removed {filepath}")
                            elif os.path.isdir(filepath):
                                shutil.rmtree(filepath)
                                print(f"Removed {filepath}")
                        except Exception as e:
                            print(f"Error deleting {filepath}: {e}")

    # Delete user cache files
        username = getpass.getuser()
        home_directory = os.path.join('C:\\', 'Users', username)
        appdata_directories = [
            os.path.join(home_directory, 'AppData', 'Local','OneDrive')
        ]
        for appdata_dir in appdata_directories:
            delete_files_in_directory(appdata_dir)

        # Delete system log files
        delete_files_in_directory('/var/log')

        # Delete user log files
        parent_frame = system_junk_frame  # Define the "parent_frame" variable
        user_log_directory = os.path.join('C:\\', 'Users', username, 'AppData', 'Local', 'Temp')
        delete_files_in_directory(user_log_directory)

        # Delete downloaded files
        downloads_directory = os.path.join('C:\\', 'Users', username, 'Downloads')
        delete_files_in_directory(downloads_directory) 
        
        remove_duplicates(downloads_directory)
    
    def list_user_cache_files():
        username = getpass.getuser()
        user_cache_files = []

        # Search in user's home directory
        home_directory = os.path.join('C:\\', 'Users', username)
        user_cache_files.extend(list_cache_files(home_directory))

        # Search in AppData directories
        appdata_directories = [
            os.path.join(home_directory, 'AppData', 'Local'),
            os.path.join(home_directory, 'AppData', 'Roaming')
        ]
        for appdata_dir in appdata_directories:
            user_cache_files.extend(list_cache_files(appdata_dir))

        return len(user_cache_files)

    def list_cache_files(directory):
        cache_files = []
        for root, dirs, files in os.walk(directory):
            for file in files:
                if file.endswith('.cache'):  # Change the extension to match your cache files
                    cache_files.append(os.path.join(root, file))
        return cache_files

    def count_files_in_directory(directory):
        count = 0
        for _, _, files in os.walk(directory):
            count += len(files)
        return count

    def create_system_junk_functional_frame(parent_frame):
        
        new_frame = tk.Frame(parent_frame, bg="black")
        new_frame.place(x=0, y=0, relwidth=1, relheight=1)

        canvas = tk.Canvas(new_frame, bg="black")
        canvas.pack(side="left", fill="both", expand=True)

        scrollable_frame = tk.Frame(canvas, bg="black")

        scrollbar = tk.Scrollbar(new_frame, orient="vertical", command=canvas.yview)
        #scrollbar.pack(side="right", fill="y")

        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")

        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

        canvas.bind_all("<MouseWheel>", _on_mousewheel)

        output_label_temp = tk.Label(scrollable_frame, text="Temporary Files:", font=("New York", 20, "bold"), fg="white", bg="black")
        output_label_temp.pack()

        temp_dir = tempfile.gettempdir()
        temp_files_count = len(os.listdir(temp_dir))
        temp_files_label = tk.Label(scrollable_frame, text=f"{temp_files_count} found", font=("New York", 12), fg="white", bg="black")
        temp_files_label.pack(padx=269, pady=5)   

        output_label_cache = tk.Label(scrollable_frame, text="User Cache Files:", font=("New York", 20, "bold"), fg="white", bg="black")
        output_label_cache.pack()

        user_cache_files_count = list_user_cache_files()
        user_cache_files_label = tk.Label(scrollable_frame, text=f"{user_cache_files_count} found", font=("New York", 12), fg="white", bg="black")
        user_cache_files_label.pack(padx=269, pady=5)   

        output_label_logs = tk.Label(scrollable_frame, text="System Log Files:", font=("New York", 20, "bold"), fg="white", bg="black")
        output_label_logs.pack()

        system_logs_count = count_files_in_directory('/var/log')
        system_logs_label = tk.Label(scrollable_frame, text=f"{system_logs_count} found", font=("New York", 12), fg="white", bg="black")
        system_logs_label.pack(padx=269, pady=5)

        output_label_user_logs = tk.Label(scrollable_frame, text="User Log Files:", font=("New York", 20, "bold"), fg="white", bg="black")
        output_label_user_logs.pack()

        user_logs_count = count_files_in_directory(os.path.join('C:\\', 'Users', getpass.getuser(), 'AppData', 'Local', 'Logs'))
        user_logs_label = tk.Label(scrollable_frame, text=f"{user_logs_count} found", font=("New York", 12), fg="white", bg="black")
        user_logs_label.pack(padx=269, pady=5)

        output_label_downloads = tk.Label(scrollable_frame, text="Downloaded Files:", font=("New York", 20, "bold"), fg="white", bg="black")
        output_label_downloads.pack()

        downloads_count = count_files_in_directory(os.path.join('C:\\', 'Users', getpass.getuser(), 'Downloads'))
        downloads_label = tk.Label(scrollable_frame, text=f"{downloads_count} found", font=("New York", 12), fg="white", bg="black")
        downloads_label.pack(padx=269, pady=5)
        
        delete_button = tk.Button(system_junk_frame, text="Delete Files", font=("New York", 20), bg="#FB4570", fg="white",command=delete_files)
        delete_button.place(x=400, y=600)
        
        return new_frame
    
    def remove_duplicates(directory):
        for root, dirs, files in os.walk(directory):
            filedict = {}
            for filename in files:
                filepath = os.path.join(root, filename)

                # Check if file is a duplicate
                match = re.search(r'^(.*?)\((\d+)\)(\.[^.]*)?$', filename)
                if match:
                    name = match.group(1)
                    number = int(match.group(2))
                    ext = match.group(3) or ''

                    # Add file to dictionary with name as key and number as value
                    if name not in filedict:
                        filedict[name] = [(number, filepath, ext)]
                    else:
                        filedict[name].append((number, filepath, ext))

            # Rename files in each group
            for name in filedict:
                files = filedict[name]
                files.sort(key=lambda x: x[0])
                print(files)
                latest = files[-1][1]
                ext = files[-1][2]

                for number, filepath, _ in files[:-1]:
                    print(f"Deleted duplicate file: {filepath}")
                    os.remove(filepath)

                os.rename(latest, os.path.join(root, f"{name}{ext}"))
                print(f"Renamed {latest} to {name}{ext}")
    
    def bttn(x, y, img1, img2, cmd):
        image_a = ImageTk.PhotoImage(Image.open(img1))
        image_b = ImageTk.PhotoImage(Image.open(img2)) 
        def on_enter(e):
            mybtn['image'] = image_b
        def on_leave(e):
            mybtn['image'] = image_a     
        mybtn = Button(system_junk_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=0, command=cmd, relief=FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.place(x=x, y=y)

    bttn(270,550, r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_buttons\Group1(sys_junk).png", r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_buttons\Group2(sys_junk).png", cmd1)
    
    melon_info = ImageTk.PhotoImage(file= r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_icons\melon_info.png")
    melon_info_label = tk.Label(system_junk_frame, image=melon_info, bg="black")
    melon_info_label.photo = melon_info  # To prevent garbage collection
    melon_info_label.place(x=190, y=250)
    melon_info_label1 = tk.Label(system_junk_frame, text="Rejuvenates your system", font=("Gotham", 18), fg="#478778", bg="black")
    melon_info_label1.place(x=270, y=260)
    melon_info_label2 = tk.Label(system_junk_frame, text="Breathe new life into your PC by sweeping away those ", font=("Arial", 14), fg="#A072BE", bg="black")
    melon_info_label2.place(x=270, y=290)
    melon_info_label3 = tk.Label(system_junk_frame, text="temporary files, say hello to space and smoother performance!.", font=("Arial", 14), fg="#A072BE", bg="black")
    melon_info_label3.place(x=270, y=316)
    
    leaf_info = ImageTk.PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_icons\leaf_info.png")
    leaf_info_label = tk.Label(system_junk_frame, image=leaf_info, bg="black")
    leaf_info_label.photo = leaf_info  # To prevent garbage collection
    leaf_info_label.place(x=190, y=370)
    leaf_info_label1 = tk.Label(system_junk_frame, text="Resolves all kinds of errors", font=("Gotham", 18), fg="#478778", bg="black")
    leaf_info_label1.place(x=270, y=380)
    leaf_info_label2 = tk.Label(system_junk_frame, text="Get rid of all those pesky errors and crashes that have been.", font=("Arial", 14), fg="#A072BE", bg="black")
    leaf_info_label2.place(x=270, y=410)
    
    sys_image = ImageTk.PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\Main_home_image\SystemJunk.png")
    sys_image_label = tk.Label(system_junk_frame, image=sys_image, bg="black")
    sys_image_label.photo = sys_image  # To prevent garbage collection
    sys_image_label.place(x=790, y=0)
    
    
    
    return system_junk_frame


def create_trash_bin_frame(root):
    trash_bin_frame = tk.Frame(root, bg="black")
    trash_bin_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label = tk.Label(trash_bin_frame, text="Trash Bin", font=("New York", 70),fg = "#2E765E", bg = "black",bd=10, )
    main_label.place(x=175, y=40)
    info_label1 = tk.Label(trash_bin_frame, text="Empty the trash bin and free up space on your PC-", font=("New York", 20,"bold"),fg = "#F1CCD7", bg = "black",)
    info_label1.place(x=190, y=160)
    info_label2 = tk.Label(trash_bin_frame, text="Recover valuable disk space.", font=("New York", 20,"bold"),fg = "#F1CCD7", bg = "black")
    info_label2.place(x=190, y=195)
    recycle_bin = 'C:\\$Recycle.Bin' 
    try:    
    # Calling the built-in function to delete 
    # the data inside Recycle-Bin 
        winshell.recycle_bin().empty(confirm=False, 
            show_progress=False, sound=True) 
    
    # Print that the deletion in successful 
        print("Recycle Bin is emptied now!") 
    
    except: 
        # Printing that the Recyclce-Bin is already Empty! 
        print("Recycle Bin is already empty!")
        
    def cmd1():
        try:
            winshell.recycle_bin().empty()
            print("Recycle Bin emptied successfully!")
        except Exception as e:
            print(f"Error emptying recycle bin: {e}")
            # You can log the error, display a message to the user, or perform other error-handling actions here
        
        space_deleted_mb = calculate_deleted_file_size()            
        new_frame = create_trash_bin_functional_frame(trash_bin_frame,space_deleted_mb=None)
    
    def calculate_deleted_file_size():
        try:
            # Get the size of the recycle bin before emptying
            initial_size = winshell.recycle_bin().info.total_size
            winshell.recycle_bin().empty()
            # Get the size of the recycle bin after emptying
            final_size = winshell.recycle_bin().info.total_size
            # Calculate the space deleted in megabytes
            space_deleted_mb = (initial_size - final_size) / (1024 * 1024)
            return space_deleted_mb
        except Exception as e:
            print(f"Error emptying recycle bin: {e}")
            return 0  # Return 0 if an error occurs
        
    def bttn(x, y, img1, img2, cmd):
        image_a = ImageTk.PhotoImage(Image.open(img1))
        image_b = ImageTk.PhotoImage(Image.open(img2)) 
        def on_enter(e):
            mybtn['image'] = image_b
        def on_leave(e):
            mybtn['image'] = image_a     
        mybtn = Button(trash_bin_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=0, command=cmd, relief=FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.place(x=x, y=y)
    # Call to create button
    bttn(270,550, r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_buttons\Group1(trash).png", r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_buttons\Group2(trash).png", cmd1)
    
    trash_can=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_icons\trash_can.png")
    trash_can_label = tk.Label(trash_bin_frame, image=trash_can,bg="black")
    trash_can_label.photo=trash_can # To prevent garbage collection
    trash_can_label.place(x=190, y=250)
    trash_can_label1 = tk.Label(trash_bin_frame, text="Empties all bins at once", font=("Gotham",18),fg = "#167D7F", bg = "black")
    trash_can_label1.place(x=270, y=260)
    trash_can_label2 = tk.Label(trash_bin_frame, text="There is no need to browse all drives to look for their bins.", font=("Arial",14),fg = "#B6E2D3", bg = "black")
    trash_can_label2.place(x=270, y=290)
    
    
    def create_trash_bin_functional_frame(parent_frame,space_deleted_mb=None):
        new_frame = tk.Frame(parent_frame, bg="black")
        new_frame.place(x=0, y=0, relwidth=1, relheight=1)

        canvas = tk.Canvas(new_frame, bg="black")
        canvas.pack(side="left", fill="both", expand=True) 
        
        if space_deleted_mb is not None:
        # Display the space deleted information
            space_label = tk.Label(new_frame, text=f"Space Deleted: {space_deleted_mb:.2f} MB", font=("Arial", 16), fg="#FFFFFF", bg="black")
            space_label.place(x=10, y=10)  # Adjust the coordinates as needed

        space_deleted_mb = calculate_deleted_file_size()
        create_trash_bin_functional_frame(trash_bin_frame, space_deleted_mb)
        
        return new_frame
    
    window_image=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_icons\window.png")
    window_image_label = tk.Label(trash_bin_frame, image=window_image,bg="black")
    window_image_label.photo=window_image # To prevent garbage collection
    window_image_label.place(x=190, y=370)
    window_image_label1 = tk.Label(trash_bin_frame, text="Avoids various file errors", font=("Gotham",18),fg = "#167D7F", bg = "black")
    window_image_label1.place(x=270, y=380)
    window_image_label2 = tk.Label(trash_bin_frame, text="Prevents errors that occur due to the presence of temporary files.", font=("Arial",14),fg = "#B6E2D3", bg = "black")
    window_image_label2.place(x=270, y=410)
    
    
    fish1_img=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\Main_home_image\TrashBin.png")
    fish1_img_label = tk.Label(trash_bin_frame, image=fish1_img,bg="black")
    fish1_img_label.photo=fish1_img # To prevent garbage collection
    fish1_img_label.place(x=800, y=0)

    return trash_bin_frame

def create_security_frame(root):
    security_frame = tk.Frame(root, bg="black")
    security_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label = tk.Label(security_frame, text="Security", font=("New York", 70),fg = "#870A30", bg = "black",bd=10, )
    main_label.place(x=175, y=40)
    info_label1 = tk.Label(security_frame, text="Perform an in-depth checkup of your pc", font=("New York", 20,"bold"),fg = "#B8390E", bg = "black",)
    info_label1.place(x=190, y=160)
    info_label2 = tk.Label(security_frame, text="for all kinds of vulnerabilites", font=("New York", 20,"bold"),fg = "#B8390E", bg = "black")
    info_label2.place(x=190, y=195)
    
    def cmd1():
        print('Button 1 clicked')
        
    # Button creation function integrated
    def bttn(x, y, img1, img2, cmd):
        image_a = ImageTk.PhotoImage(Image.open(img1))
        image_b = ImageTk.PhotoImage(Image.open(img2)) 
        def on_enter(e):
            mybtn['image'] = image_b
        def on_leave(e):
            mybtn['image'] = image_a     
        mybtn = Button(security_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=0, command=cmd, relief=FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.place(x=x, y=y)
        
    # Call to create button
    bttn(270,550, r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_buttons\Group1(security).png", r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_buttons\Group2(security).png", cmd1)
    
    dog_image=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_icons\priv1.png")
    dog_image_label = tk.Label(security_frame, image=dog_image,bg="black")
    dog_image_label.photo=dog_image # To prevent garbage collection
    dog_image_label.place(x=190, y=250)
    
    priv_image=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_icons\priv.png")
    priv_image_label = tk.Label(security_frame, image=priv_image,bg="black")
    priv_image_label.photo=priv_image # To prevent garbage collection
    priv_image_label.place(x=190, y=370)
    
    dog_image_label1 = tk.Label(security_frame, text="Detects and removes malacious files", font=("Gotham",18),fg = "#DC4731", bg = "black")
    dog_image_label1.place(x=270, y=260)
    dog_image_label2 = tk.Label(security_frame, text="Allows to review,study and eliminate all of ", font=("Arial",14),fg = "#FFF3D9", bg = "black")
    dog_image_label2.place(x=270, y=290)
    dog_image_label3 = tk.Label(security_frame, text="the found threats in an instant.", font=("Gotham",14),fg = "#FFF3D9", bg = "black")
    dog_image_label3.place(x=270, y=316)
    
    
    priv_image_label1 = tk.Label(security_frame, text="Protects your privacy", font=("Gotham",18),fg = "#DC4731", bg = "black")
    priv_image_label1.place(x=270, y=380)
    priv_image_label2 = tk.Label(security_frame, text="Instantly remove your browsing history, along with ", font=("Arial",14),fg = "#FFF3D9", bg = "black")
    priv_image_label2.place(x=270, y=410)
    priv_image_label3 = tk.Label(security_frame, text="traces of your online and offline activities.", font=("Arial",14),fg = "#FFF3D9", bg = "black")
    priv_image_label3.place(x=270, y=435)
    
    
    tiger_iamge=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\Main_home_image\Security.png")
    tiger_image_label = tk.Label(security_frame, image=tiger_iamge,bg="black")
    tiger_image_label.photo=tiger_iamge # To prevent garbage collection
    tiger_image_label.place(x=730, y=0)
    
    return security_frame

def create_maintenance_frame(root):
    maintenance_frame = tk.Frame(root, bg="black")
    maintenance_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label= tk.Label(maintenance_frame, text="Maintenance", font=("New York", 70),fg = "#0F1E64", bg = "black",bd=10, )
    main_label.place(x=175, y=40)
    
    info_label1 = tk.Label(maintenance_frame, text="Keep your PC in top shape with regular ", font=("New York", 20,"bold"),fg = "#1C9B8E", bg = "black",)
    info_label1.place(x=190, y=160)
    info_label2 = tk.Label(maintenance_frame, text="maintenance and optimization.", font=("New York", 20,"bold"),fg = "#1C9B8E", bg = "black")
    info_label2.place(x=190, y=195)
    
    def cmd1():
        print('Button 1 clicked')
    # Button creation function integrated
    def bttn(x, y, img1, img2, cmd):
        image_a = ImageTk.PhotoImage(Image.open(img1))
        image_b = ImageTk.PhotoImage(Image.open(img2)) 
        def on_enter(e):
            mybtn['image'] = image_b
        def on_leave(e):
            mybtn['image'] = image_a     
        mybtn = Button(maintenance_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=0, command=cmd, relief=FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.place(x=x, y=y)
    # Call to create button
    bttn(270,550, r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_buttons\Group1(maintain).png", r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_buttons\Group2(maintain).png", cmd1)
    
    mario_image=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_icons\mario.png")
    mario_image_label = tk.Label(maintenance_frame, image=mario_image,bg="black")
    mario_image_label.photo=mario_image # To prevent garbage collection
    mario_image_label.place(x=190, y=250)
    mario_image_label1 = tk.Label(maintenance_frame, text="Optimizes your PC", font=("Gotham",18),fg = "#1477B2", bg = "black")
    mario_image_label1.place(x=270, y=260)
    mario_image_label2 = tk.Label(maintenance_frame, text="Boost your computer's speed by clearing out ", font=("Arial",14),fg = "#778A35", bg = "black")
    mario_image_label2.place(x=270, y=290)
    mario_image_label3 = tk.Label(maintenance_frame, text="the clutter: refresh the cache, tidy up RAM, and ", font=("Arial",14),fg = "#778A35", bg = "black")
    mario_image_label3.place(x=270, y=316)
    mario_image_label4 = tk.Label(maintenance_frame, text="streamline startup processes.", font=("Arial",14),fg = "#778A35", bg = "black")
    mario_image_label4.place(x=270, y=340)
    
    builder_image = PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_icons\builder.png")
    builder_image_label = tk.Label(maintenance_frame, image=builder_image,bg="black")
    builder_image_label.photo=builder_image # To prevent garbage collection
    builder_image_label.place(x=190, y=380)
    builder_image_label1 = tk.Label(maintenance_frame, text="Fixes common PC issues", font=("Gotham",18),fg = "#1477B2", bg = "black")
    builder_image_label1.place(x=270, y=390)
    builder_image_label2 = tk.Label(maintenance_frame, text="Detects and fixes common issues that can ", font=("Arial",14),fg = "#778A35", bg = "black")
    builder_image_label2.place(x=270, y=420)
    builder_image_label3 = tk.Label(maintenance_frame, text="cause PC errors and crashes.", font=("Arial",14),fg = "#778A35", bg = "black")
    builder_image_label3.place(x=270, y=445)
    
    peacock_image = PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\Main_home_image\maintenaince.png")
    peacock_image_label = tk.Label(maintenance_frame, image=peacock_image,bg="black")
    peacock_image_label.photo=peacock_image # To prevent garbage collection
    peacock_image_label.place(x=740, y=55)
    
    return maintenance_frame

def create_uninstaller_frame(root):
    uninstaller_frame = tk.Frame(root, bg="black")
    uninstaller_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label = tk.Label(uninstaller_frame, text="Uninstaller", font=("New York", 70),fg = "#634F40", bg = "black",bd=10, )
    main_label.place(x=175, y=40)
    info_label1 = tk.Label(uninstaller_frame, text="Maximize device efficiency by clearing unnecessary apps,", font=("New York", 20,"bold"),fg = "#E2CBBE", bg = "black",)
    info_label1.place(x=190, y=160)
    info_label2 = tk.Label(uninstaller_frame, text="reclaiming precious space, and unleashing full performance.", font=("New York", 20,"bold"),fg = "#E2CBBE", bg = "black")
    info_label2.place(x=190, y=195)
    
    def cmd1():
        print('Button 1 clicked')
    # Button creation function integrated
    def bttn(x, y, img1, img2, cmd):
        image_a = ImageTk.PhotoImage(Image.open(img1))
        image_b = ImageTk.PhotoImage(Image.open(img2)) 
        def on_enter(e):
            mybtn['image'] = image_b
        def on_leave(e):
            mybtn['image'] = image_a     
        mybtn = Button(uninstaller_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=0, command=cmd, relief=FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.place(x=x, y=y)
    # Call to create button
    bttn(270,550, r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_buttons\Group1(uninstaller).png", r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_buttons\Group2(uninstaller).png", cmd1)
    
    venom=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_icons\venom.png")
    venom_label = tk.Label(uninstaller_frame, image=venom,bg="black")
    venom_label.photo=venom # To prevent garbage collection
    venom_label.place(x=190, y=250)
    venom_label1 = tk.Label(uninstaller_frame, text="Purge all programs simultaneously.", font=("Gotham",18),fg = "#3F4146", bg = "black")
    venom_label1.place(x=270, y=260)
    venom_label2 = tk.Label(uninstaller_frame, text="Free up your device's breathing room and enhance its performance by ", font=("Arial",14),fg = "#D8B08A", bg = "black")
    venom_label2.place(x=270, y=290)
    venom_label3 = tk.Label(uninstaller_frame, text="reclaiming valuable space, and unlocking full potential.", font=("Arial",14),fg = "#D8B08A", bg = "black")
    venom_label3.place(x=270, y=316)
    
    fish_bear=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_icons\fish_bear.png")
    fish_bear_label = tk.Label(uninstaller_frame, image=fish_bear,bg="black")
    fish_bear_label.photo=fish_bear # To prevent garbage collection
    fish_bear_label.place(x=190, y=370)
    fish_bear_label1 = tk.Label(uninstaller_frame, text="Clutter and strees free system", font=("Gotham",18),fg = "#3F4146", bg = "black")
    fish_bear_label1.place(x=270, y=380)
    fish_bear_label2 = tk.Label(uninstaller_frame, text="Toss out those unwanted apps and programs cluttering up your device,", font=("Arial",14),fg = "#D8B08A", bg = "black")
    fish_bear_label2.place(x=270, y=410)
    fish_bear_label3 = tk.Label(uninstaller_frame, text="clearing the path for smoother operations.", font=("Arial",14),fg = "#D8B08A", bg = "black")
    fish_bear_label3.place(x=270, y=440)
    
    bear_image=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\Main_home_image\Uninstaller.png")
    bear_image_label = tk.Label(uninstaller_frame, image=bear_image,bg="black")
    bear_image_label.photo=bear_image # To prevent garbage collection
    bear_image_label.place(x=890, y=50)
    
    return uninstaller_frame

def create_updater_frame(root):
    updater_frame = tk.Frame(root, bg="black")
    updater_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label= tk.Label(updater_frame, text="Updater", font=("New York", 70),fg = "#756AB6", bg = "black",bd=10, )
    main_label.place(x=175, y=40)
    info_label1 = tk.Label(updater_frame, text="Ensure your system's safety and security by staying on ", font=("New York", 20,"bold"),fg = "#AC87C5", bg = "black",)
    info_label1.place(x=190, y=160)
    info_label2 = tk.Label(updater_frame, text="top ofsoftware updates ,keep your digital fortress safe.", font=("New York", 20,"bold"),fg = "#AC87C5", bg = "black")
    info_label2.place(x=190, y=195)
    
    def cmd1():
        print('Button 1 clicked')
    # Button creation function integrated
    def bttn(x, y, img1, img2, cmd):
        image_a = ImageTk.PhotoImage(Image.open(img1))
        image_b = ImageTk.PhotoImage(Image.open(img2)) 
        def on_enter(e):
            mybtn['image'] = image_b
        def on_leave(e):
            mybtn['image'] = image_a     
        mybtn = Button(updater_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=0, command=cmd, relief=FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.place(x=x, y=y)
    # Call to create button
    bttn(270,550, r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_buttons\Group1(updater).png", r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_buttons\Group2(updater).png", cmd1)
    
    prime_image=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_icons\prime.png")
    prime_image_label = tk.Label(updater_frame, image=prime_image,bg="black")
    prime_image_label.photo=prime_image # To prevent garbage collection
    prime_image_label.place(x=190, y=250)
    prime_image_label1 = tk.Label(updater_frame, text="Streamline your software updates", font=("Gotham",18),fg = "#870A30", bg = "black")
    prime_image_label1.place(x=270, y=260)
    prime_image_label2 = tk.Label(updater_frame, text="Update all your software in one swift move, keeping your system", font=("Arial",14),fg = "#FFE5E5", bg = "black")
    prime_image_label2.place(x=270, y=290)
    prime_image_label3 = tk.Label(updater_frame, text="running smoothly and protected against potential vulnerabilities. ", font=("Arial",14),fg = "#FFE5E5", bg = "black")
    prime_image_label3.place(x=270, y=316)
    
    care_image=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_icons\care.png")
    care_image_label = tk.Label(updater_frame, image=care_image,bg="black")
    care_image_label.photo=care_image # To prevent garbage collection
    care_image_label.place(x=190, y=370)
    care_image_label1 = tk.Label(updater_frame, text="Steer clear of application errors", font=("Gotham",18),fg = "#870A30", bg = "black")
    care_image_label1.place(x=270, y=380)
    care_image_label2 = tk.Label(updater_frame, text="Stay clear of broken files and malware by updating all your software ,", font=("Arial",14),fg = "#FFE5E5", bg = "black")
    care_image_label2.place(x=270, y=410)
    care_image_label3 = tk.Label(updater_frame, text="at once ensuring your digital space remains secure and glitch-free.", font=("Arial",14),fg = "#FFE5E5", bg = "black")
    care_image_label3.place(x=270, y=435)
    
    snake_image=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\Main_home_image\Updater.png")
    snake_image_label = tk.Label(updater_frame, image=snake_image,bg="black")
    snake_image_label.photo=snake_image # To prevent garbage collection
    snake_image_label.place(x=850, y=70)

    
    return updater_frame

def create_extensions_frame(root):
    extensions_frame = tk.Frame(root, bg="black")
    extensions_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label= tk.Label(extensions_frame, text="Extensions", font=("New York", 70),fg = "#DBDFAA", bg = "black",bd=10, )
    main_label.place(x=175, y=40)
    info_label1 = tk.Label(extensions_frame, text="Effortlessly orchestrate your space and", font=("New York", 20,"bold"),fg = "#3FBEE0", bg = "black",)
    info_label1.place(x=190, y=160)
    info_label2 = tk.Label(extensions_frame, text="control your installed web and app extensions.", font=("New York", 20,"bold"),fg = "#3FBEE0", bg = "black")
    info_label2.place(x=190, y=195)
    
    def cmd1():
        print('Button 1 clicked')
    # Button creation function integrated
    def bttn(x, y, img1, img2, cmd):
        image_a = ImageTk.PhotoImage(Image.open(img1))
        image_b = ImageTk.PhotoImage(Image.open(img2)) 
        def on_enter(e):
            mybtn['image'] = image_b
        def on_leave(e):
            mybtn['image'] = image_a     
        mybtn = Button(extensions_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=0, command=cmd, relief=FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.place(x=x, y=y)
    # Call to create button
    bttn(270,550, r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_buttons\Group1(extensions).png", r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_buttons\Group2(extensions).png", cmd1)
    
    puzz_image=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_icons\puzzle.png")
    puzz_image_label = tk.Label(extensions_frame, image=puzz_image,bg="black")
    puzz_image_label.photo=puzz_image # To prevent garbage collection
    puzz_image_label.place(x=190, y=250)
    puzz_image_label1 = tk.Label(extensions_frame, text="Monitor installed browser extensions", font=("Gotham",18),fg = "#193830", bg = "black")
    puzz_image_label1.place(x=270, y=260)
    puzz_image_label2 = tk.Label(extensions_frame, text="Effortlessly oversee all web extensions installed on ", font=("Arial",14),fg = "#E9DAC4", bg = "black")
    puzz_image_label2.place(x=270, y=290)
    puzz_image_label3 = tk.Label(extensions_frame, text="the system for an optimized browsing experience.", font=("Arial",14),fg = "#E9DAC4", bg = "black")
    puzz_image_label3.place(x=270, y=316)
    
    arm_image=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_icons\arm.png")
    arm_image_label = tk.Label(extensions_frame, image=arm_image,bg="black")
    arm_image_label.photo=arm_image # To prevent garbage collection
    arm_image_label.place(x=190, y=370)
    arm_image_label1 = tk.Label(extensions_frame, text="Update all web extensions at once", font=("Gotham",18),fg = "#193830", bg = "black")
    arm_image_label1.place(x=270, y=380)
    arm_image_label2 = tk.Label(extensions_frame, text="Choose to delete or update the extensions", font=("Arial",14),fg = "#E9DAC4", bg = "black")
    arm_image_label2.place(x=270, y=410)
    arm_image_label3 = tk.Label(extensions_frame, text="you find useful .", font=("Arial",14),fg = "#E9DAC4", bg = "black")
    arm_image_label3.place(x=270, y=435)
    
    dog_image = PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\Main_home_image\extension.png")
    dog_image_label = tk.Label(extensions_frame, image=dog_image,bg="black")
    dog_image_label.photo=dog_image # To prevent garbage collection
    dog_image_label.place(x=730, y=50)
    
    return extensions_frame

def create_file_space_frame(root):
    file_space_frame = tk.Frame(root, bg="black")
    file_space_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label= tk.Label(file_space_frame, text="File Space", font=("New York", 70),fg = "#B06161", bg = "black",bd=10, )
    main_label.place(x=175, y=40)
    info_label1 = tk.Label(file_space_frame, text="Dive deep into your system storage and ", font=("New York", 20,"bold"),fg = "#A87C7C", bg = "black",)
    info_label1.place(x=190, y=160)
    info_label2 = tk.Label(file_space_frame, text="manipulate data as per the usecase.", font=("New York", 20,"bold"),fg = "#A87C7C", bg = "black")
    info_label2.place(x=190, y=195)
    
    def cmd1():
        print('Button 1 clicked')
    # Button creation function integrated
    def bttn(x, y, img1, img2, cmd):
        image_a = ImageTk.PhotoImage(Image.open(img1))
        image_b = ImageTk.PhotoImage(Image.open(img2)) 
        def on_enter(e):
            mybtn['image'] = image_b
        def on_leave(e):
            mybtn['image'] = image_a     
        mybtn = Button(file_space_frame, image=image_a, borderwidth=0,highlightthickness=0, bd=0, command=cmd,relief=FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.place(x=x, y=y)
    # Call to create button
    bttn(270,550, r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_buttons\Group1(file_space).png", r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_buttons\Group2(file_space).png", cmd1)
    
    brain_image=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_icons\brain.png")
    brain_image_label = tk.Label(file_space_frame, image=brain_image,bg="black")
    brain_image_label.photo=brain_image # To prevent garbage collection
    brain_image_label.place(x=190, y=250)
    brain_image_label1 = tk.Label(file_space_frame, text="Provides in-depth storage overview", font=("Gotham",18),fg = "#43766C", bg = "black")
    brain_image_label1.place(x=270, y=260)
    brain_image_label2 = tk.Label(file_space_frame, text="Gain insights into your system's storage capacity and usage,", font=("Arial",14),fg = "white", bg = "black")
    brain_image_label2.place(x=270, y=290)
    brain_image_label3 = tk.Label(file_space_frame, text="allowing you to manage it effectively for peak performance.", font=("Arial",14),fg = "white", bg = "black")
    brain_image_label3.place(x=270, y=316)
    
    mem_image=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_icons\mem.png")
    mem_image_label = tk.Label(file_space_frame, image=mem_image,bg="black")
    mem_image_label.photo=mem_image # To prevent garbage collection
    mem_image_label.place(x=190, y=370)
    mem_image_label1 = tk.Label(file_space_frame, text="Control over crucial system files", font=("Gotham",18),fg = "#43766C", bg = "black")
    mem_image_label1.place(x=270, y=380)
    mem_image_label2 = tk.Label(file_space_frame, text="Manipulate and view hidden or other important", font=("Arial",14),fg = "white", bg = "black")
    mem_image_label2.place(x=270, y=410)
    mem_image_label3 = tk.Label(file_space_frame, text="files made by the system .", font=("Arial",14),fg = "white", bg = "black")
    mem_image_label3.place(x=270, y=435)
    
    lion_image=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\Main_home_image\FileSpace.png")
    lion_image_label = tk.Label(file_space_frame, image=lion_image,bg="black")
    lion_image_label.photo=lion_image # To prevent garbage collection
    lion_image_label.place(x=800, y=50)

    return file_space_frame

def create_large_files_frame(root):
    large_files_frame = tk.Frame(root, bg="black")
    large_files_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label = tk.Label(large_files_frame, text="Large Files", font=("New York", 70),fg = "#607274", bg = "black",bd=10, )
    main_label.place(x=175, y=40)
    info_label1 = tk.Label(large_files_frame, text="Locate and remove large files you did not", font=("New York", 20,"bold"),fg = "#DED0B6", bg = "black",)   
    info_label1.place(x=190, y=160)
    info_label2 = tk.Label(large_files_frame, text="open for months.", font=("New York", 20,"bold"),fg = "#DED0B6", bg = "black")
    info_label2.place(x=190, y=195)
    
    def cmd1():
        print('Button 1 clicked')
    # Button creation function integrated
    def bttn(x, y, img1, img2, cmd):
        image_a = ImageTk.PhotoImage(Image.open(img1))
        image_b = ImageTk.PhotoImage(Image.open(img2)) 
        def on_enter(e):
            mybtn['image'] = image_b
        def on_leave(e):
            mybtn['image'] = image_a     
        mybtn = Button(large_files_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=0, command=cmd, relief=FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.place(x=x, y=y)
    # Call to create button
    bttn(270,550, r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_buttons\Group1(large_files).png", r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_buttons\Group2(large_files).png", cmd1)
    
    burj_image=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_icons\burj.png")
    burj_image_label = tk.Label(large_files_frame, image=burj_image,bg="black")
    burj_image_label.photo=burj_image # To prevent garbage collection
    burj_image_label.place(x=190, y=250)
    burj_image_label1 = tk.Label(large_files_frame, text="Finds your file graveyards", font=("Gotham",18),fg = "#7D7463", bg = "black")
    burj_image_label1.place(x=270, y=260)
    burj_image_label2 = tk.Label(large_files_frame, text="Lets you easily identify numerous forgotten items to", font=("Arial",14),fg = "#5C5470", bg = "black")
    burj_image_label2.place(x=270, y=290)
    burj_image_label3 = tk.Label(large_files_frame, text="decide on getting rid of them.", font=("Arial",14),fg = "#5C5470", bg = "black")
    burj_image_label3.place(x=270, y=316)
    
    whale_image=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_icons\whale_fin.png")
    whale_image_label = tk.Label(large_files_frame, image=whale_image,bg="black")
    whale_image_label.photo=whale_image # To prevent garbage collection
    whale_image_label.place(x=190, y=370)
    whale_image_label1 = tk.Label(large_files_frame, text="Easily sorts through your files", font=("Gotham",18),fg = "#7D7463", bg = "black")
    whale_image_label1.place(x=270, y=380)
    whale_image_label2 = tk.Label(large_files_frame, text="Offers simple and handy filters to review and ", font=("Arial",14),fg = "#5C5470", bg = "black")
    whale_image_label2.place(x=270, y=410)
    whale_image_label3 = tk.Label(large_files_frame, text="remove unneeded files quickly.", font=("Arial",14),fg = "#5C5470", bg = "black")
    whale_image_label3.place(x=270, y=435)
    
    elephant_image=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\Main_home_image\LargeFiles.png")
    elephant_image_label = tk.Label(large_files_frame, image=elephant_image,bg="black")
    elephant_image_label.photo=elephant_image # To prevent garbage collection
    elephant_image_label.place(x=760, y=0)
    
    return large_files_frame

def create_cloud_frame(root):
    cloud_frame = tk.Frame(root, bg="black")
    cloud_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label = tk.Label(cloud_frame, text="Cloud", font=("New York", 70),fg = "#303C8B", bg = "black",bd=10, )
    main_label.place(x=175, y=40)
    info_label1 = tk.Label(cloud_frame, text="Effortlessly oversee and regulate your ", font=("New York", 20,"bold"),fg = "#E36387", bg = "black",)
    info_label1.place(x=190, y=160)
    info_label2 = tk.Label(cloud_frame, text="cloud storage solutions with ease.", font=("New York", 20,"bold"),fg = "#E36387", bg = "black")
    info_label2.place(x=190, y=195)
    
    def cmd1():
        print('Button 1 clicked')
    # Button creation function integrated
    def bttn(x, y, img1, img2, cmd):
        image_a = ImageTk.PhotoImage(Image.open(img1))
        image_b = ImageTk.PhotoImage(Image.open(img2)) 
        def on_enter(e):
            mybtn['image'] = image_b
        def on_leave(e):
            mybtn['image'] = image_a     
        mybtn = Button(cloud_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=0, command=cmd, relief=FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.place(x=x, y=y)
    # Call to create button
    bttn(270,550, r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_buttons\Group1(cloud).png", r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_buttons\Group2(cloud).png", cmd1)
    
    cloud_image=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_icons\connect_cloud.png")
    cloud_image_label = tk.Label(cloud_frame, image=cloud_image,bg="black")
    cloud_image_label.photo=cloud_image # To prevent garbage collection
    cloud_image_label.place(x=190, y=250)
    cloud_image_label1 = tk.Label(cloud_frame, text="Keep track of all cloud accounts", font=("Gotham",18),fg = "#492E87", bg = "black")
    cloud_image_label1.place(x=270, y=260)
    cloud_image_label2 = tk.Label(cloud_frame, text="Back up files across the various cloud ", font=("Arial",14),fg = "#9A86A4", bg = "black")
    cloud_image_label2.place(x=270, y=290)
    cloud_image_label3 = tk.Label(cloud_frame, text="storage accounts used by the user.", font=("Arial",14),fg = "#9A86A4", bg = "black")
    cloud_image_label3.place(x=270, y=316)
    
    like_cloud=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_icons\like_cloud.png")
    like_cloud_label = tk.Label(cloud_frame, image=like_cloud,bg="black")
    like_cloud_label.photo=like_cloud # To prevent garbage collection
    like_cloud_label.place(x=190, y=370)
    like_cloud_label1 = tk.Label(cloud_frame, text="Safeguard important files", font=("Gotham",18),fg = "#492E87", bg = "black")
    like_cloud_label1.place(x=270, y=380)
    like_cloud_label2 = tk.Label(cloud_frame, text="Back up the files you deem precious or for", font=("Arial",14),fg = "#9A86A4", bg = "black")
    like_cloud_label2.place(x=270, y=410)
    like_cloud_label3 = tk.Label(cloud_frame, text="a later use in the cloud for safety.", font=("Arial",14),fg = "#9A86A4", bg = "black")
    like_cloud_label3.place(x=270, y=435)
    
    eagle_image=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\Main_home_image\Cloud.png")
    eagle_image_label = tk.Label(cloud_frame, image=eagle_image,bg="black")
    eagle_image_label.photo=eagle_image # To prevent garbage collection
    eagle_image_label.place(x=720, y=60)
    
    return cloud_frame


child_window = None

def create_child_window(root):
    child_window = tk.Toplevel(root)
    child_window.geometry("237x649+-300+70")
    child_window.overrideredirect(True)

    canvas = tk.Canvas(child_window, width=237, height=649, highlightthickness=0)
    canvas.pack(fill=tk.BOTH, expand=True)

    create_vertical_gradient_rectangle(canvas, 0, 0, 237, 649, "#928DAB","#1F1C2C")

    child_window.bind("<B1-Motion>", lambda event: child_window.geometry("237x649+-300+70"))

    tk.Label(child_window).pack()
    
    button_labels = ["System Junk", "   Trash Bin", "     Security", "Maintenance", "  Uninstaller",
                    "    Updater", "Extensions", "File Space", "Large Files", "       Cloud"]

    icon_filenames = [r"C:\Users\sam\Desktop\PYTHON\pyimg\child_window_icons\system-junk.png",
                r"C:\Users\sam\Desktop\PYTHON\pyimg\child_window_icons\trash-bin.png",
                r"C:\Users\sam\Desktop\PYTHON\pyimg\child_window_icons\security.png",
                r"C:\Users\sam\Desktop\PYTHON\pyimg\child_window_icons\maintenance.png",
                r"C:\Users\sam\Desktop\PYTHON\pyimg\child_window_icons\uninstaller.png",
                r"C:\Users\sam\Desktop\PYTHON\pyimg\child_window_icons\updater.png",
                r"C:\Users\sam\Desktop\PYTHON\pyimg\child_window_icons\extensions.png",
                r"C:\Users\sam\Desktop\PYTHON\pyimg\child_window_icons\file-space.png",
                r"C:\Users\sam\Desktop\PYTHON\pyimg\child_window_icons\large-files.png",
                r"C:\Users\sam\Desktop\PYTHON\pyimg\child_window_icons\cloud.png"]

    child_buttons = []  # Store Button objects
    button_images = []  # Store PhotoImage objects
    icon_sizes = [(26, 26), (30, 30), (30, 30), (30, 30), (30, 30),
                (30, 30), (30, 30), (30, 30), (30, 30), (35, 35)]

    for i, (label, icon_filename, icon_size) in enumerate(zip(button_labels, icon_filenames, icon_sizes)):
        def on_enter(event, button):
            button.configure(bg="#3FBEE0", relief=tk.RAISED), button.configure(fg="white")

        def on_leave(event, button):
            button.configure(bg="black", relief=tk.FLAT), button.configure(fg="white")

        resized_image = resize_image(icon_filename, icon_size)

        button_images.append(resized_image)  # Store the PhotoImage object
        button = tk.Button(child_window, text=label, image=resized_image, compound=tk.LEFT,
                            fg="white",bg="black", font=("Garamond", 10,),
                            relief=tk.FLAT, highlightthickness=0, overrelief=tk.RAISED,
                            padx=10, pady=5, bd=0, width=180, height=35)
        button.pack(fill=tk.X)
        button.place(x=20, y=40 + i * 58)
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

main_logo =  PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\main_frame_icons\main_logo.png")
main_logo_label = tk.Label(root, image=main_logo)
main_texture = PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\textures\texture3.png")
main_texture_label = tk.Label(root, image=main_texture)
main_welcome = PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\textures\welcome_image.png")
main_trash_pick = PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\textures\trash_pick.png")
main_trash_pick_label = tk.Label(root, image=main_trash_pick)
main_left_arrow = PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\textures\arrow_left.png")
main_left_arrow_label = tk.Label(root, image=main_left_arrow)
main_right_arrow = PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\textures\arrow_right.png")
main_right_arrow_label = tk.Label(root, image=main_right_arrow)
main_prompt=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\textures\prompt.png")
main_prompt_label = tk.Label(root, image=main_prompt)
main_blob=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\textures\blob.png")
main_blob_label = tk.Label(root, image=main_blob)
main_blob_arrow=PhotoImage(file=r"C:\Users\sam\Desktop\PYTHON\pyimg\textures\blob_lines.png")
main_blob_arrow_label = tk.Label(root, image=main_blob_arrow)

main_canvas = tk.Canvas(root, width=1280, height=720, highlightthickness=0)
main_canvas.pack(fill=tk.BOTH, expand=True)

create_smooth_horizontal_gradient_rectangle(main_canvas, 0, 0, 1280, 720, "#97930EF", "#F9C30D1")

scaled_texture = main_texture.subsample(main_texture.width() // 1280, main_texture.height() // 720)
main_texture_id=main_canvas.create_image(640, 360,image=scaled_texture)
main_logo_id=main_canvas.create_image(660, 260, image=main_logo)
main_welcome_id=main_canvas.create_image(660, 180, image=main_welcome)
main_trash_pick_id=main_canvas.create_image(1100, 3000, image=main_trash_pick)
main_left_arrow_id=main_canvas.create_image(270, 70, image=main_left_arrow)
main_right_arrow_id=main_canvas.create_image(1200, 300, image=main_right_arrow)
main_prompt_id=main_canvas.create_image(320, 450, image=main_prompt)
main_blob_id=main_canvas.create_image(330, 510, image=main_blob)
main_blob_arrow_id=main_canvas.create_image(360, 620, image=main_blob_arrow)

child_window = create_child_window(root)
root.bind("<Configure>", lambda event: root.after(1, update_child_window_position, event))
root.mainloop()