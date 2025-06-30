import tkinter as tk
from tkinter import *
from tkinter import Button, FLAT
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

def on_enter(event, button):
    button.config(bg='white')

def on_leave(event, button):
    button.config(bg='#004ff9')  # Change it back to the original color

def on_button_click(button, buttons_list):
    for btn in buttons_list:
        btn.config(relief=tk.RAISED, bd=0)  # Reset relief and border for all buttons

    button.config(relief=tk.SUNKEN, bd=3)  # Set the clicked button's relief and border
    if button["text"] == "System Junk":
        system_junk_frame.tkraise()
    elif button["text"] == "Trash Bin":
        trash_bin_frame.tkraise()
    elif button["text"] == "Security":
        security_frame.tkraise()
    elif button["text"] == "Maintenance":
        maintenance_frame.tkraise()
    elif button["text"] == "Uninstaller":
        uninstaller_frame.tkraise()
    elif button["text"] == "Updater":
        updater_frame.tkraise()
    elif button["text"] == "Extensions":
        extensions_frame.tkraise()
    elif button["text"] == "File Space":
        file_space_frame.tkraise()
    elif button["text"] == "Large Files":
        large_files_frame.tkraise()
    elif button["text"] == "Cloud":
        cloud_frame.tkraise()
def create_system_junk_frame(root):
    system_junk_frame = tk.Frame(root, bg="#9DBC98")
    system_junk_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label = tk.Label(system_junk_frame, text="System Junk", font=("New York", 70), fg="#FB4570", bg="#9DBC98", bd=10)
    main_label.place(x=175, y=50)
    info_label1 = tk.Label(system_junk_frame, text="Sweep away the digital dust, amp up performance,", font=("New York", 20, "bold"), fg="#EF7C8E", bg="#9DBC98")
    info_label1.place(x=200, y=145)
    info_label2 = tk.Label(system_junk_frame, text="and reclaim that precious free space!!", font=("New York", 20, "bold"), fg="#EF7C8E", bg="#9DBC98")
    info_label2.place(x=200, y=177)  

    def cmd1():
        print('Button 1 clicked')
    def bttn(x, y, img1, img2, cmd):
        image_a = ImageTk.PhotoImage(Image.open(img1))
        image_b = ImageTk.PhotoImage(Image.open(img2)) 
        def on_enter(e):
            mybtn['image'] = image_b
        def on_leave(e):
            mybtn['image'] = image_a     
        mybtn = Button(system_junk_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=1, command=cmd, relief=FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.place(x=x, y=y)
    # Call to create button
    bttn(270,550, r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group1(sys_junk).png", r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group2(sys_junk).png", cmd1)
    
    melon_info = ImageTk.PhotoImage(file= r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/melon_info.png")
    melon_info_label = tk.Label(system_junk_frame, image=melon_info, bg="#9DBC98")
    melon_info_label.photo = melon_info  # To prevent garbage collection
    melon_info_label.place(x=190, y=250)
    melon_info_label1 = tk.Label(system_junk_frame, text="Rejuvenates your system", font=("Gotham", 18), fg="#478778", bg="#9DBC98")
    melon_info_label1.place(x=270, y=260)
    melon_info_label2 = tk.Label(system_junk_frame, text="Breathe new life into your PC by sweeping away those temporary", font=("Arial", 14), fg="#A072BE", bg="#9DBC98")
    melon_info_label2.place(x=270, y=290)
    melon_info_label3 = tk.Label(system_junk_frame, text="files, say hello to space and smoother performance!.", font=("Arial", 14), fg="#A072BE", bg="#9DBC98")
    melon_info_label3.place(x=270, y=310)
    
    leaf_info = ImageTk.PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/leaf_info.png")
    leaf_info_label = tk.Label(system_junk_frame, image=leaf_info, bg="#9DBC98")
    leaf_info_label.photo = leaf_info  # To prevent garbage collection
    leaf_info_label.place(x=190, y=370)
    leaf_info_label1 = tk.Label(system_junk_frame, text="Resolves all kinds of errors", font=("Gotham", 18), fg="#478778", bg="#9DBC98")
    leaf_info_label1.place(x=270, y=380)
    leaf_info_label2 = tk.Label(system_junk_frame, text="Get rid of all those pesky errors and crashes that have been.", font=("Arial", 14), fg="#A072BE", bg="#9DBC98")
    leaf_info_label2.place(x=270, y=410)
    
    sys_image = ImageTk.PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_animals/deeeer.png")
    sys_image_label = tk.Label(system_junk_frame, image=sys_image, bg="#9DBC98")
    sys_image_label.photo = sys_image  # To prevent garbage collection
    sys_image_label.place(x=680, y=0)
    
    return system_junk_frame
   

def create_trash_bin_frame(root):
    trash_bin_frame = tk.Frame(root, bg="#E2808A")
    trash_bin_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label = tk.Label(trash_bin_frame, text="Trash Bin", font=("New York", 70),fg = "#2E765E", bg = "#E2808A",bd=10, )
    main_label.place(x=175, y=50)
    info_label1 = tk.Label(trash_bin_frame, text="Empty the trash bin and free up space on your PC -", font=("New York", 20,"bold"),fg = "#F1CCD7", bg = "#E2808A",)
    info_label1.place(x=200, y=145)
    info_label2 = tk.Label(trash_bin_frame, text="Recover valuable disk space and keep your system clutter-free.", font=("New York", 20,"bold"),fg = "#F1CCD7", bg = "#E2808A")
    info_label2.place(x=200, y=177)
    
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
        mybtn = Button(trash_bin_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=1, command=cmd, relief=FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.place(x=x, y=y)
    # Call to create button
    bttn(270,550, r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group 1(trash).png", r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group 2(trash).png", cmd1)
    
    trash_can=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/trash_can.png")
    trash_can_label = tk.Label(trash_bin_frame, image=trash_can,bg="#E2808A")
    trash_can_label.photo=trash_can # To prevent garbage collection
    trash_can_label.place(x=190, y=250)
    trash_can_label1 = tk.Label(trash_bin_frame, text="Empties all bins at once", font=("Gotham",18),fg = "#167D7F", bg = "#E2808A")
    trash_can_label1.place(x=270, y=260)
    trash_can_label2 = tk.Label(trash_bin_frame, text="There is no need to browse all drives and apps to look for their trash bins.", font=("Arial",14),fg = "#B6E2D3", bg = "#E2808A")
    trash_can_label2.place(x=270, y=290)
    
    
    window_image=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/window.png")
    window_image_label = tk.Label(trash_bin_frame, image=window_image,bg="#E2808A")
    window_image_label.photo=window_image # To prevent garbage collection
    window_image_label.place(x=190, y=370)
    window_image_label1 = tk.Label(trash_bin_frame, text="Avoids various file errors", font=("Gotham",18),fg = "#167D7F", bg = "#E2808A")
    window_image_label1.place(x=270, y=380)
    window_image_label2 = tk.Label(trash_bin_frame, text="Prevents errors and crashes that occur due to the presence of temporary files.", font=("Arial",14),fg = "#B6E2D3", bg = "#E2808A")
    window_image_label2.place(x=270, y=410)
    
    
    fish1_img=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_animals/fish1.png")
    fish1_img_label = tk.Label(trash_bin_frame, image=fish1_img,bg="#E2808A")
    fish1_img_label.photo=fish1_img # To prevent garbage collection
    fish1_img_label.place(x=760, y=0)

    return trash_bin_frame

def create_security_frame(root):
    security_frame = tk.Frame(root, bg="#FE995D")
    security_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label = tk.Label(security_frame, text="Security", font=("New York", 70),fg = "#870A30", bg = "#FE995D",bd=10, )
    main_label.place(x=175, y=50)
    info_label1 = tk.Label(security_frame, text="Perform an in-depth checkup of your pc", font=("New York", 20,"bold"),fg = "#B8390E", bg = "#FE995D",)
    info_label1.place(x=200, y=145)
    info_label2 = tk.Label(security_frame, text="for all kinds of vulnerabilites", font=("New York", 20,"bold"),fg = "#B8390E", bg = "#FE995D")
    info_label2.place(x=200, y=177)
    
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
        mybtn = Button(security_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=1, command=cmd, relief=FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.place(x=x, y=y)
    # Call to create button
    bttn(270,550, r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group1(security).png", r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group2(security).png", cmd1)
    
    dog_image=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/priv1.png")
    dog_image_label = tk.Label(security_frame, image=dog_image,bg="#FE995D")
    dog_image_label.photo=dog_image # To prevent garbage collection
    dog_image_label.place(x=190, y=250)
    
    priv_image=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/priv.png")
    priv_image_label = tk.Label(security_frame, image=priv_image,bg="#FE995D")
    priv_image_label.photo=priv_image # To prevent garbage collection
    priv_image_label.place(x=190, y=370)
    
    dog_image_label1 = tk.Label(security_frame, text="Detects and removes malacious files", font=("Gotham",18),fg = "#DC4731", bg = "#FE995D")
    dog_image_label1.place(x=270, y=260)
    dog_image_label2 = tk.Label(security_frame, text="Allows to review,study and eliminate all of ", font=("Arial",14),fg = "#FFF3D9", bg = "#FE995D")
    dog_image_label2.place(x=270, y=290)
    dog_image_label3 = tk.Label(security_frame, text="the found threats in an instant.", font=("Gotham",14),fg = "#FFF3D9", bg = "#FE995D")
    dog_image_label3.place(x=270, y=310)
    
    
    priv_image_label1 = tk.Label(security_frame, text="Protects your privacy", font=("Gotham",18),fg = "#DC4731", bg = "#FE995D")
    priv_image_label1.place(x=270, y=380)
    priv_image_label2 = tk.Label(security_frame, text="Instantly remove your browsing history, along with ", font=("Arial",14),fg = "#FFF3D9", bg = "#FE995D")
    priv_image_label2.place(x=270, y=410)
    priv_image_label3 = tk.Label(security_frame, text="traces of your online and offline activities.", font=("Arial",14),fg = "#FFF3D9", bg = "#FE995D")
    priv_image_label3.place(x=270, y=430)
    
    
    tiger_iamge=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_animals/tiger.png")
    tiger_image_label = tk.Label(security_frame, image=tiger_iamge,bg="#FE995D")
    tiger_image_label.photo=tiger_iamge # To prevent garbage collection
    tiger_image_label.place(x=700, y=0)
    
    return security_frame

def create_maintenance_frame(root):
    maintenance_frame = tk.Frame(root, bg="#C1C2AD")
    maintenance_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label= tk.Label(maintenance_frame, text="Maintenance", font=("New York", 70),fg = "#0F1E64", bg = "#C1C2AD",bd=10, )
    main_label.place(x=175, y=50)
    
    info_label1 = tk.Label(maintenance_frame, text="Keep your PC in top shape with regular ", font=("New York", 20,"bold"),fg = "#1C9B8E", bg = "#C1C2AD",)
    info_label1.place(x=200, y=145)
    info_label2 = tk.Label(maintenance_frame, text="maintenance and optimization.", font=("New York", 20,"bold"),fg = "#1C9B8E", bg = "#C1C2AD")
    info_label2.place(x=200, y=177)
    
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
        mybtn = Button(maintenance_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=1, command=cmd, relief=FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.place(x=x, y=y)
    # Call to create button
    bttn(270,550, r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group1(maintain).png", r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group2(maintain).png", cmd1)
    
    mario_image=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/mario.png")
    mario_image_label = tk.Label(maintenance_frame, image=mario_image,bg="#C1C2AD")
    mario_image_label.photo=mario_image # To prevent garbage collection
    mario_image_label.place(x=190, y=250)
    mario_image_label1 = tk.Label(maintenance_frame, text="Optimizes your PC", font=("Gotham",18),fg = "#1477B2", bg = "#C1C2AD")
    mario_image_label1.place(x=270, y=260)
    mario_image_label2 = tk.Label(maintenance_frame, text="Boost your computer's speed by clearing out ", font=("Arial",14),fg = "#778A35", bg = "#C1C2AD")
    mario_image_label2.place(x=270, y=290)
    mario_image_label3 = tk.Label(maintenance_frame, text="the clutter: refresh the cache, tidy up RAM, and ", font=("Arial",14),fg = "#778A35", bg = "#C1C2AD")
    mario_image_label3.place(x=270, y=310)
    mario_image_label4 = tk.Label(maintenance_frame, text="streamline startup processes.", font=("Arial",14),fg = "#778A35", bg = "#C1C2AD")
    mario_image_label4.place(x=270, y=330)
    
    builder_image = PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/builder.png")
    builder_image_label = tk.Label(maintenance_frame, image=builder_image,bg="#C1C2AD")
    builder_image_label.photo=builder_image # To prevent garbage collection
    builder_image_label.place(x=190, y=370)
    builder_image_label1 = tk.Label(maintenance_frame, text="Fixes common PC issues", font=("Gotham",18),fg = "#1477B2", bg = "#C1C2AD")
    builder_image_label1.place(x=270, y=380)
    builder_image_label2 = tk.Label(maintenance_frame, text="Detects and fixes common issues that can ", font=("Arial",14),fg = "#778A35", bg = "#C1C2AD")
    builder_image_label2.place(x=270, y=410)
    builder_image_label3 = tk.Label(maintenance_frame, text="cause PC errors and crashes.", font=("Arial",14),fg = "#778A35", bg = "#C1C2AD")
    builder_image_label3.place(x=270, y=430)
    
    peacock_image = PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_animals/peacock.png")
    peacock_image_label = tk.Label(maintenance_frame, image=peacock_image,bg="#C1C2AD")
    peacock_image_label.photo=peacock_image # To prevent garbage collection
    peacock_image_label.place(x=570, y=40)
    
    return maintenance_frame

def create_uninstaller_frame(root):
    uninstaller_frame = tk.Frame(root, bg="#FF2768")
    uninstaller_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label = tk.Label(uninstaller_frame, text="Uninstaller", font=("New York", 70),fg = "#634F40", bg = "#FF2768",bd=10, )
    main_label.place(x=175, y=50)
    info_label1 = tk.Label(uninstaller_frame, text="Maximize device efficiency by parting ways with unnecessary apps,", font=("New York", 20,"bold"),fg = "#E2CBBE", bg = "#FF2768",)
    info_label1.place(x=200, y=145)
    info_label2 = tk.Label(uninstaller_frame, text="reclaiming precious space, and unleashing full performance.", font=("New York", 20,"bold"),fg = "#E2CBBE", bg = "#FF2768")
    info_label2.place(x=200, y=177)
    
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
        mybtn = Button(uninstaller_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=1, command=cmd, relief=FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.place(x=x, y=y)
    # Call to create button
    bttn(270,550, r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group1(uninstaller).png", r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group2(uninstaller).png", cmd1)
    
    venom=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/venom.png")
    venom_label = tk.Label(uninstaller_frame, image=venom,bg="#FF2768")
    venom_label.photo=venom # To prevent garbage collection
    venom_label.place(x=190, y=250)
    venom_label1 = tk.Label(uninstaller_frame, text="Purge all programs simultaneously.", font=("Gotham",18),fg = "#3F4146", bg = "#FF2768")
    venom_label1.place(x=270, y=260)
    venom_label2 = tk.Label(uninstaller_frame, text="Free up your device's breathing room and enhance its performance by bidding ", font=("Arial",14),fg = "#D8B08A", bg = "#FF2768")
    venom_label2.place(x=270, y=290)
    venom_label3 = tk.Label(uninstaller_frame, text="adieu to unwanted apps, reclaiming valuable space, and unlocking full potential.", font=("Arial",14),fg = "#D8B08A", bg = "#FF2768")
    venom_label3.place(x=270, y=310)
    
    fish_bear=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/fish_bear.png")
    fish_bear_label = tk.Label(uninstaller_frame, image=fish_bear,bg="#FF2768")
    fish_bear_label.photo=fish_bear # To prevent garbage collection
    fish_bear_label.place(x=190, y=370)
    fish_bear_label1 = tk.Label(uninstaller_frame, text="Clutter and strees free system", font=("Gotham",18),fg = "#3F4146", bg = "#FF2768")
    fish_bear_label1.place(x=270, y=380)
    fish_bear_label2 = tk.Label(uninstaller_frame, text="Toss out those unwanted apps and programs cluttering up your device,", font=("Arial",14),fg = "#D8B08A", bg = "#FF2768")
    fish_bear_label2.place(x=270, y=410)
    fish_bear_label3 = tk.Label(uninstaller_frame, text="clearing the path for smoother operations.", font=("Arial",14),fg = "#D8B08A", bg = "#FF2768")
    fish_bear_label3.place(x=270, y=430)
    
    bear_image=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_animals/bear1.png")
    bear_image_label = tk.Label(uninstaller_frame, image=bear_image,bg="#FF2768")
    bear_image_label.photo=bear_image # To prevent garbage collection
    bear_image_label.place(x=780, y=110)
    
    return uninstaller_frame

def create_updater_frame(root):
    updater_frame = tk.Frame(root, bg="#E0AED0")
    updater_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label= tk.Label(updater_frame, text="Updater", font=("New York", 70),fg = "#756AB6", bg = "#E0AED0",bd=10, )
    main_label.place(x=175, y=50)
    info_label1 = tk.Label(updater_frame, text="Ensure your system's safety and security by staying on top of, ", font=("New York", 20,"bold"),fg = "#AC87C5", bg = "#E0AED0",)
    info_label1.place(x=200, y=145)
    info_label2 = tk.Label(updater_frame, text="software updates , keep your digital fortress fortified.", font=("New York", 20,"bold"),fg = "#AC87C5", bg = "#E0AED0")
    info_label2.place(x=200, y=177)
    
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
        mybtn = Button(updater_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=1, command=cmd, relief=FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.place(x=x, y=y)
    # Call to create button
    bttn(270,550, r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group1(updater).png", r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group2(updater).png", cmd1)
    
    prime_image=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/prime.png")
    prime_image_label = tk.Label(updater_frame, image=prime_image,bg="#E0AED0")
    prime_image_label.photo=prime_image # To prevent garbage collection
    prime_image_label.place(x=190, y=250)
    prime_image_label1 = tk.Label(updater_frame, text="Streamline your software updates", font=("Gotham",18),fg = "#870A30", bg = "#E0AED0")
    prime_image_label1.place(x=270, y=260)
    prime_image_label2 = tk.Label(updater_frame, text="Update all your software in one swift move, keeping your system", font=("Arial",14),fg = "#FFE5E5", bg = "#E0AED0")
    prime_image_label2.place(x=270, y=290)
    prime_image_label3 = tk.Label(updater_frame, text="running smoothly and protected against potential vulnerabilities. ", font=("Arial",14),fg = "#FFE5E5", bg = "#E0AED0")
    prime_image_label3.place(x=270, y=310)
    
    care_image=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/care.png")
    care_image_label = tk.Label(updater_frame, image=care_image,bg="#E0AED0")
    care_image_label.photo=care_image # To prevent garbage collection
    care_image_label.place(x=190, y=370)
    care_image_label1 = tk.Label(updater_frame, text="Steer clear of application errors", font=("Gotham",18),fg = "#870A30", bg = "#E0AED0")
    care_image_label1.place(x=270, y=380)
    care_image_label2 = tk.Label(updater_frame, text="Stay clear of broken files and malware by updating all your software at once,", font=("Arial",14),fg = "#FFE5E5", bg = "#E0AED0")
    care_image_label2.place(x=270, y=410)
    care_image_label3 = tk.Label(updater_frame, text="ensuring your digital space remains secure and glitch-free.", font=("Arial",14),fg = "#FFE5E5", bg = "#E0AED0")
    care_image_label3.place(x=270, y=430)
    
    snake_image=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_animals/snake1.png")
    snake_image_label = tk.Label(updater_frame, image=snake_image,bg="#E0AED0")
    snake_image_label.photo=snake_image # To prevent garbage collection
    snake_image_label.place(x=760, y=0)

    
    return updater_frame

def create_extensions_frame(root):
    extensions_frame = tk.Frame(root, bg="#9C7350")
    extensions_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label= tk.Label(extensions_frame, text="Extensions", font=("New York", 70),fg = "#DBDFAA", bg = "#9C7350",bd=10, )
    main_label.place(x=175, y=50)
    info_label1 = tk.Label(extensions_frame, text="Effortlessly orchestrate your space and", font=("New York", 20,"bold"),fg = "#3FBEE0", bg = "#9C7350",)
    info_label1.place(x=200, y=145)
    info_label2 = tk.Label(extensions_frame, text="control your installed web and app extensions.", font=("New York", 20,"bold"),fg = "#3FBEE0", bg = "#9C7350")
    info_label2.place(x=200, y=177)
    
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
        mybtn = Button(extensions_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=1, command=cmd, relief=FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.place(x=x, y=y)
    # Call to create button
    bttn(270,550, r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group1(extensions).png", r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group2(extensions).png", cmd1)
    
    puzz_image=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/puzzle.png")
    puzz_image_label = tk.Label(extensions_frame, image=puzz_image,bg="#9C7350")
    puzz_image_label.photo=puzz_image # To prevent garbage collection
    puzz_image_label.place(x=190, y=250)
    puzz_image_label1 = tk.Label(extensions_frame, text="Monitor installed browser extensions", font=("Gotham",18),fg = "#193855", bg = "#9C7350")
    puzz_image_label1.place(x=270, y=260)
    puzz_image_label2 = tk.Label(extensions_frame, text="Effortlessly oversee all web extensions installed on ", font=("Arial",14),fg = "#E9DAC4", bg = "#9C7350")
    puzz_image_label2.place(x=270, y=290)
    puzz_image_label3 = tk.Label(extensions_frame, text="the system for an optimized browsing experience.", font=("Arial",14),fg = "#E9DAC4", bg = "#9C7350")
    puzz_image_label3.place(x=270, y=310)
    
    arm_image=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/arm.png")
    arm_image_label = tk.Label(extensions_frame, image=arm_image,bg="#9C7350")
    arm_image_label.photo=arm_image # To prevent garbage collection
    arm_image_label.place(x=190, y=370)
    arm_image_label1 = tk.Label(extensions_frame, text="Update all web extensions at once", font=("Gotham",18),fg = "#193855", bg = "#9C7350")
    arm_image_label1.place(x=270, y=380)
    arm_image_label2 = tk.Label(extensions_frame, text="Choose to delete or update the extensions", font=("Arial",14),fg = "#E9DAC4", bg = "#9C7350")
    arm_image_label2.place(x=270, y=410)
    arm_image_label3 = tk.Label(extensions_frame, text="you find useful .", font=("Arial",14),fg = "#E9DAC4", bg = "#9C7350")
    arm_image_label3.place(x=270, y=430)
    
    dog_image = PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_animals/dog1.png")
    dog_image_label = tk.Label(extensions_frame, image=dog_image,bg="#9C7350")
    dog_image_label.photo=dog_image # To prevent garbage collection
    dog_image_label.place(x=600, y=60)
    
    return extensions_frame

def create_file_space_frame(root):
    file_space_frame = tk.Frame(root, bg="#A9B388")
    file_space_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label= tk.Label(file_space_frame, text="File Space", font=("New York", 70),fg = "#B06161", bg = "#A9B388",bd=10, )
    main_label.place(x=175, y=50)
    info_label1 = tk.Label(file_space_frame, text="Dive deep into your system storage and ", font=("New York", 20,"bold"),fg = "#A87C7C", bg = "#A9B388",)
    info_label1.place(x=200, y=145)
    info_label2 = tk.Label(file_space_frame, text="manipulate data as per the usecase.", font=("New York", 20,"bold"),fg = "#A87C7C", bg = "#A9B388")
    info_label2.place(x=200, y=177)
    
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
        mybtn = Button(file_space_frame, image=image_a, borderwidth=0,highlightthickness=0, bd=1, command=cmd,relief=FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.place(x=x, y=y)
    # Call to create button
    bttn(270,550, r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group1(file_space).png", r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group2(file_space).png", cmd1)
    
    brain_image=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/brain.png")
    brain_image_label = tk.Label(file_space_frame, image=brain_image,bg="#A9B388")
    brain_image_label.photo=brain_image # To prevent garbage collection
    brain_image_label.place(x=190, y=250)
    brain_image_label1 = tk.Label(file_space_frame, text="Provides in-depth storage overview", font=("Gotham",18),fg = "#43766C", bg = "#A9B388")
    brain_image_label1.place(x=270, y=260)
    brain_image_label2 = tk.Label(file_space_frame, text="Gain comprehensive insights into your system's storage capacity and usage,", font=("Arial",14),fg = "#302B28", bg = "#A9B388")
    brain_image_label2.place(x=270, y=290)
    brain_image_label3 = tk.Label(file_space_frame, text="allowing you to manage it effectively for peak performance and efficiency.", font=("Arial",14),fg = "#302B28", bg = "#A9B388")
    brain_image_label3.place(x=270, y=310)
    
    mem_image=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/mem.png")
    mem_image_label = tk.Label(file_space_frame, image=mem_image,bg="#A9B388")
    mem_image_label.photo=mem_image # To prevent garbage collection
    mem_image_label.place(x=190, y=370)
    mem_image_label1 = tk.Label(file_space_frame, text="Control over crucial system files", font=("Gotham",18),fg = "#43766C", bg = "#A9B388")
    mem_image_label1.place(x=270, y=380)
    mem_image_label2 = tk.Label(file_space_frame, text="Manipulate and view hidden or other important", font=("Arial",14),fg = "#302B28", bg = "#A9B388")
    mem_image_label2.place(x=270, y=410)
    mem_image_label3 = tk.Label(file_space_frame, text="files made by the system .", font=("Arial",14),fg = "#302B28", bg = "#A9B388")
    mem_image_label3.place(x=270, y=430)
    
    lion_image=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_animals/lion3.png")
    lion_image_label = tk.Label(file_space_frame, image=lion_image,bg="#A9B388")
    lion_image_label.photo=lion_image # To prevent garbage collection
    lion_image_label.place(x=750, y=0)

    return file_space_frame

def create_large_files_frame(root):
    large_files_frame = tk.Frame(root, bg="#B2A59B")
    large_files_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label = tk.Label(large_files_frame, text="Large Files", font=("New York", 70),fg = "#607274", bg = "#B2A59B",bd=10, )
    main_label.place(x=175, y=50)
    info_label1 = tk.Label(large_files_frame, text="Locate and remove large files you did not", font=("New York", 20,"bold"),fg = "#DED0B6", bg = "#B2A59B",)   
    info_label1.place(x=200, y=145)
    info_label2 = tk.Label(large_files_frame, text="open for months.", font=("New York", 20,"bold"),fg = "#DED0B6", bg = "#B2A59B")
    info_label2.place(x=200, y=177)
    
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
        mybtn = Button(large_files_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=1, command=cmd, relief=FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.place(x=x, y=y)
    # Call to create button
    bttn(270,550, r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group1(large_files).png", r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group2(large_files).png", cmd1)
    
    burj_image=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/burj.png")
    burj_image_label = tk.Label(large_files_frame, image=burj_image,bg="#B2A59B")
    burj_image_label.photo=burj_image # To prevent garbage collection
    burj_image_label.place(x=190, y=250)
    burj_image_label1 = tk.Label(large_files_frame, text="Finds your file graveyards", font=("Gotham",18),fg = "#7D7463", bg = "#B2A59B")
    burj_image_label1.place(x=270, y=260)
    burj_image_label2 = tk.Label(large_files_frame, text="Lets you easily identify numerous forgotten items to", font=("Arial",14),fg = "#5C5470", bg = "#B2A59B")
    burj_image_label2.place(x=270, y=290)
    burj_image_label3 = tk.Label(large_files_frame, text="decide on getting rid of them.", font=("Arial",14),fg = "#5C5470", bg = "#B2A59B")
    burj_image_label3.place(x=270, y=310)
    
    whale_image=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/whale_fin.png")
    whale_image_label = tk.Label(large_files_frame, image=whale_image,bg="#B2A59B")
    whale_image_label.photo=whale_image # To prevent garbage collection
    whale_image_label.place(x=190, y=370)
    whale_image_label1 = tk.Label(large_files_frame, text="Easily sorts through your files", font=("Gotham",18),fg = "#7D7463", bg = "#B2A59B")
    whale_image_label1.place(x=270, y=380)
    whale_image_label2 = tk.Label(large_files_frame, text="Offers simple and handy filters to review and ", font=("Arial",14),fg = "#5C5470", bg = "#B2A59B")
    whale_image_label2.place(x=270, y=410)
    whale_image_label3 = tk.Label(large_files_frame, text="remove unneeded files quickly.", font=("Arial",14),fg = "#5C5470", bg = "#B2A59B")
    whale_image_label3.place(x=270, y=430)
    
    elephant_image=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_animals/ele.png")
    elephant_image_label = tk.Label(large_files_frame, image=elephant_image,bg="#B2A59B")
    elephant_image_label.photo=elephant_image # To prevent garbage collection
    elephant_image_label.place(x=600, y=60)
    
    return large_files_frame

def create_cloud_frame(root):
    cloud_frame = tk.Frame(root, bg="#93BFCF")
    cloud_frame.place(x=0, y=0, relwidth=1, relheight=1)
    main_label = tk.Label(cloud_frame, text="Cloud", font=("New York", 70),fg = "#553C8B", bg = "#93BFCF",bd=10, )
    main_label.place(x=175, y=50)
    info_label1 = tk.Label(cloud_frame, text="Effortlessly oversee and regulate your cloud ", font=("New York", 20,"bold"),fg = "#E36387", bg = "#93BFCF",)
    info_label1.place(x=200, y=145)
    info_label2 = tk.Label(cloud_frame, text="storage solutions with ease.", font=("New York", 20,"bold"),fg = "#E36387", bg = "#93BFCF")
    info_label2.place(x=200, y=177)
    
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
        mybtn = Button(cloud_frame, image=image_a, borderwidth=0, highlightthickness=0, bd=1, command=cmd, relief=FLAT)
        mybtn.bind('<Enter>', on_enter)
        mybtn.bind('<Leave>', on_leave)
        mybtn.place(x=x, y=y)
    # Call to create button
    bttn(270,550, r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group1(cloud).png", r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_buttons/Group2(cloud).png", cmd1)
     
    cloud_image=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/connect_cloud.png")
    cloud_image_label = tk.Label(cloud_frame, image=cloud_image,bg="#93BFCF")
    cloud_image_label.photo=cloud_image # To prevent garbage collection
    cloud_image_label.place(x=190, y=250)
    cloud_image_label1 = tk.Label(cloud_frame, text="Keep track of all cloud accounts", font=("Gotham",18),fg = "#492E87", bg = "#93BFCF")
    cloud_image_label1.place(x=270, y=260)
    cloud_image_label2 = tk.Label(cloud_frame, text="Back up files across the various cloud ", font=("Arial",14),fg = "#9A86A4", bg = "#93BFCF")
    cloud_image_label2.place(x=270, y=290)
    cloud_image_label3 = tk.Label(cloud_frame, text="storage accounts used by the user.", font=("Arial",14),fg = "#9A86A4", bg = "#93BFCF")
    cloud_image_label3.place(x=270, y=310)
    
    like_cloud=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_icons/like_cloud.png")
    like_cloud_label = tk.Label(cloud_frame, image=like_cloud,bg="#93BFCF")
    like_cloud_label.photo=like_cloud # To prevent garbage collection
    like_cloud_label.place(x=190, y=370)
    like_cloud_label1 = tk.Label(cloud_frame, text="Safeguard important files", font=("Gotham",18),fg = "#492E87", bg = "#93BFCF")
    like_cloud_label1.place(x=270, y=380)
    like_cloud_label2 = tk.Label(cloud_frame, text="Back up the files you deem precious or for", font=("Arial",14),fg = "#9A86A4", bg = "#93BFCF")
    like_cloud_label2.place(x=270, y=410)
    like_cloud_label3 = tk.Label(cloud_frame, text="a later use in the cloud for safety.", font=("Arial",14),fg = "#9A86A4", bg = "#93BFCF")
    like_cloud_label3.place(x=270, y=430)
    
    eagle_image=PhotoImage(file=r"/Users/samuelsaturn/Documents/PYTHON/pyimg/main_frame_animals/eagle1.png")
    eagle_image_label = tk.Label(cloud_frame, image=eagle_image,bg="#93BFCF")
    eagle_image_label.photo=eagle_image # To prevent garbage collection
    eagle_image_label.place(x=600, y=60)
    
    return cloud_frame

def create_sidebar(root):
    sidebar_frame = tk.Frame(root, bg="#1F1C2C", width=237, height=root.winfo_height())
    sidebar_frame.pack(side=tk.LEFT, fill=tk.Y)

    sidebar_canvas = tk.Canvas(sidebar_frame, width=237, height=root.winfo_height(), highlightthickness=0)
    sidebar_canvas.pack(fill=tk.BOTH, expand=True)

    create_vertical_gradient_rectangle(sidebar_canvas, 0, 0, 237, root.winfo_height(), "#928DAB", "#1F1C2C")

    button_labels = ["System Junk", "Trash Bin", "Security", "Maintenance", "Uninstaller",
                     "Updater", "Extensions", "File Space", "Large Files", "Cloud"]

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

    for i, (label, icon_filename) in enumerate(zip(button_labels, icon_filenames)):
        image = Image.open(icon_filename)
        resized_image = ImageTk.PhotoImage(image.resize((30, 30)))
        button = tk.Button(sidebar_canvas, text=label, image=resized_image, compound=tk.LEFT,
                           fg="#0047AB", font=("Arial", 12),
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
    sidebar_canvas.image_list = child_buttons

    return sidebar_frame

root = tk.Tk()
root.title("SHREDIO-dump-the-junk")
root.geometry("1280x720+{}+{}".format(root.winfo_screenwidth() // 2 - 640, root.winfo_screenheight() // 2 - 360))
root.resizable(False, False)

main_canvas = tk.Canvas(root, width=1280, height=720, highlightthickness=0)
main_canvas.pack(fill=tk.BOTH, expand=True)

create_smooth_horizontal_gradient_rectangle(main_canvas, 0, 0, 1280, 720, "#9795EF", "#F9C5D1")

sidebar_frame = create_sidebar(root)

# Create frames for each section (to be raised later)
system_junk_frame = tk.Frame(root, bg="#9DBC98")
trash_bin_frame = tk.Frame(root, bg="#B194AC")
security_frame = tk.Frame(root, bg="#99B0B5")
maintenance_frame = tk.Frame(root, bg="#E3B0D9")
uninstaller_frame = tk.Frame(root, bg="#DBAEAA")
updater_frame = tk.Frame(root, bg="#C5CEAE")
extensions_frame = tk.Frame(root, bg="#C0B5D6")
file_space_frame = tk.Frame(root, bg="#E8DDB5")
large_files_frame = tk.Frame(root, bg="#4F9D9D")
cloud_frame = tk.Frame(root, bg="#8186D5")

# Placeholders for the frames (to be raised later)
system_junk_frame.place(x=237, y=0, width=1043, height=720)
trash_bin_frame.place(x=237, y=0, width=1043, height=720)
security_frame.place(x=237, y=0, width=1043, height=720)
maintenance_frame.place(x=237, y=0, width=1043, height=720)
uninstaller_frame.place(x=237, y=0, width=1043, height=720)
updater_frame.place(x=237, y=0, width=1043, height=720)
extensions_frame.place(x=237, y=0, width=1043, height=720)
file_space_frame.place(x=237, y=0, width=1043, height=720)
large_files_frame.place(x=237, y=0, width=1043, height=720)
cloud_frame.place(x=237, y=0, width=1043, height=720)

root.mainloop()
