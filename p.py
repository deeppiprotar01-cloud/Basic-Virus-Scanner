import tkinter as tk
from tkinter import filedialog, messagebox

# Virus signatures
virus_signatures = [
    "virus",
    "trojan",
    "malware",
    "ransomware",
    "keylogger",
    "hack"
]

# Scan function
def scan_file():
    file_path = filedialog.askopenfilename()

    if not file_path:
        return

    try:
        with open(file_path, "r", errors="ignore") as file:
            content = file.read().lower()

        found = []

        for virus in virus_signatures:
            if virus in content:
                found.append(virus)

        result_box.delete(1.0, tk.END)

        if found:
            result_box.insert(tk.END, "⚠️ Threat Detected!\n\n")
            for item in found:
                result_box.insert(tk.END, "- " + item + "\n")
        else:
            result_box.insert(tk.END, "✅ File is Safe.")

    except Exception as e:
        messagebox.showerror("Error", str(e))


# GUI
root = tk.Tk()
root.title("Basic Virus Scanner")
root.geometry("500x400")
root.resizable(False, False)

title = tk.Label(root,
                 text="Basic Virus Scanner",
                 font=("Arial",18,"bold"),
                 fg="blue")
title.pack(pady=15)

btn = tk.Button(root,
                text="Select File & Scan",
                font=("Arial",12),
                command=scan_file)
btn.pack(pady=10)

result_box = tk.Text(root,
                     width=55,
                     height=12,
                     font=("Arial",11))
result_box.pack(pady=10)

root.mainloop()
