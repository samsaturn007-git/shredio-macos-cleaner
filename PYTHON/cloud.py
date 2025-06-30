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
