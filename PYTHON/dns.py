import subprocess
import tkinter as tk
from tkinter import simpledialog, messagebox

def flush_dns_cache():
    try:
        subprocess.run(["sudo", "killall", "-HUP", "mDNSResponder"], check=True)
        print("DNS cache flushed successfully.")
        messagebox.showinfo("Success", "DNS cache flushed successfully.")
    except subprocess.CalledProcessError as e:
        print("Error flushing DNS cache:", e)
        messagebox.showerror("Error", f"Error flushing DNS cache: {e}")

def get_password():
    root = tk.Tk()
    root.withdraw()
    password = simpledialog.askstring("Password", "Enter your password:", show='*')
    return password

def main():
    password = get_password()
    if password is not None:
        command = f"sudo -S killall -HUP mDNSResponder"
        try:
            p = subprocess.Popen(command, shell=True, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            output, error = p.communicate(password.encode())
            if p.returncode == 0:
                messagebox.showinfo("Success", "DNS cache flushed successfully.")
            else:
                messagebox.showerror("Error", f"Error flushing DNS cache: {error.decode()}")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {e}")

if __name__ == "__main__":
    main()
