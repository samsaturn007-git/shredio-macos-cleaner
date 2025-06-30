import os
import tkinter as tk
from tkinter import messagebox
import sqlite3

def clear_chrome_history():
    # Close Chrome if it's open
    os.system("pkill Chrome")

    # Path to Chrome's history database
    history_path = os.path.expanduser("~/Library/Application Support/Google/Chrome/Default/History")

    try:
        # Connect to the history database
        conn = sqlite3.connect(history_path)
        cursor = conn.cursor()

        # Delete all history items
        cursor.execute("DELETE FROM urls;")
        conn.commit()
        conn.close()

        print("Chrome browsing history cleared.")

        # Show confirmation message
        messagebox.showinfo("Privacy Updated", "Google Chrome browsing history has been cleared successfully.")

    except Exception as e:
        print("Error:", e)
        messagebox.showerror("Error", "An error occurred while clearing Chrome browsing history.")

if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()  # Hide the main window
    clear_chrome_history()
