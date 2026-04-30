import os
import tkinter as tk
from tkinter import filedialog, messagebox

def select_folder():
    folder = filedialog.askdirectory()
    if folder:
        folder_path.set(folder)

def rename_files():
    folder = folder_path.get()
    base_name = name_entry.get().strip()

    if not folder:
        messagebox.showerror("Error", "Please select a folder!")
        return

    if not base_name:
        messagebox.showerror("Error", "Please enter a base name!")
        return

    files = os.listdir(folder)

    if not files:
        messagebox.showwarning("Warning", "Folder is empty!")
        return

    count = 1

    try:
        for filename in files:
            old_path = os.path.join(folder, filename)

            # Skip directories
            if os.path.isdir(old_path):
                continue

            # Get file extension
            ext = os.path.splitext(filename)[1]

            new_name = f"{base_name}_{count}{ext}"
            new_path = os.path.join(folder, new_name)

            os.rename(old_path, new_path)
            count += 1

        messagebox.showinfo("Success", f"Renamed {count-1} files successfully!")

    except Exception as e:
        messagebox.showerror("Error", str(e))


# GUI setup
root = tk.Tk()
root.title("Bulk File Renamer")
root.geometry("400x200")

folder_path = tk.StringVar()

# Folder selection
tk.Label(root, text="Select Folder:").pack(pady=5)
tk.Entry(root, textvariable=folder_path, width=40).pack()
tk.Button(root, text="Browse", command=select_folder).pack(pady=5)

# Name input
tk.Label(root, text="Enter Base Name:").pack(pady=5)
name_entry = tk.Entry(root, width=30)
name_entry.pack()

# Rename button
tk.Button(root, text="Rename Files", command=rename_files, bg="green", fg="white").pack(pady=15)

root.mainloop()