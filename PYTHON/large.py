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

def main():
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

    # Create variables to track checkbox states
    checkboxes = []
    selected_files = []

    # Function to update selected files list
    def update_selected_files():
        selected_files.clear()
        for i, checkbox_var in enumerate(checkboxes):
            if checkbox_var.get():
                selected_files.append(large_files[i][0])

    # Function to delete selected files
    def delete_files():
        update_selected_files()
        if not selected_files:
            messagebox.showwarning("No Files Selected", "Please select at least one file to delete.")
            return
        confirm = messagebox.askyesno("Confirmation", "Are you sure you want to permanently delete the selected files?")
        if confirm:
            delete_selected_files(selected_files)
            # Destroy the frame containing the list of checkboxes
            frame.destroy()

    # Create checkboxes for each large file
    for file_path, file_size in large_files:
        checkbox_var = tk.BooleanVar()
        checkbox = tk.Checkbutton(frame, text=os.path.basename(file_path) + f" ({convert_size(file_size)})", variable=checkbox_var)
        checkbox.grid(sticky="w")
        checkboxes.append(checkbox_var)

    # Create delete button
    delete_button = tk.Button(root, text="Delete Selected Files", command=delete_files)
    delete_button.pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    main()
