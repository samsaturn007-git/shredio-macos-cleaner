import sqlite3
import os
import glob
import shutil
import tkinter as tk
from tkinter import messagebox
import math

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

if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()  # Hide the main window
    clear_safari_data()
