import tkinter as tk
from tkinter import messagebox
import time
import random

# Memory Hierarchy Structure
memory_levels = [
    {"name": "Registers", "time": 1, "data": [5, 10, 15]},
    {"name": "Cache", "time": 5, "data": [20, 25, 30]},
    {"name": "RAM", "time": 50, "data": [35, 40, 45]},
    {"name": "Disk", "time": 200, "data": [50, 55, 60]}
]

# GUI Window
root = tk.Tk()
root.title("Memory Hierarchy Visualizer")
root.geometry("600x500")
root.config(bg="#101820")

# Heading
title = tk.Label(root, text="💻 Memory Hierarchy Visualizer", font=("Arial", 20, "bold"), fg="#00FFCC", bg="#101820")
title.pack(pady=20)

# Input section
frame = tk.Frame(root, bg="#101820")
frame.pack(pady=10)

tk.Label(frame, text="Enter Memory Address:", font=("Arial", 14), fg="white", bg="#101820").grid(row=0, column=0, padx=10)
entry = tk.Entry(frame, font=("Arial", 14), width=10)
entry.grid(row=0, column=1, padx=10)

# Memory Level Labels
levels_frame = tk.Frame(root, bg="#101820")
levels_frame.pack(pady=20)

level_labels = {}
for level in memory_levels:
    lbl = tk.Label(levels_frame, text=level["name"], font=("Arial", 16, "bold"), width=20, pady=10, bg="#333333", fg="white")
    lbl.pack(pady=8)
    level_labels[level["name"]] = lbl

# Output label
output_label = tk.Label(root, text="", font=("Arial", 14), fg="#00FFCC", bg="#101820")
output_label.pack(pady=20)


# Highlight function
def highlight(level_name, color):
    lbl = level_labels[level_name]
    lbl.config(bg=color)
    root.update()
    time.sleep(0.6)


# Fetch data simulation
def fetch_data():
    try:
        address = int(entry.get())
    except ValueError:
        messagebox.showwarning("Invalid Input", "Please enter a valid numeric memory address.")
        return

    output_label.config(text="")
    for lbl in level_labels.values():
        lbl.config(bg="#333333")

    found = False
    total_time = 0

    for level in memory_levels:
        highlight(level["name"], "#00E6B8")  # Highlight level being checked
        total_time += level["time"]

        if address in level["data"]:
            highlight(level["name"], "#00FF00")
            output_label.config(text=f"✅ Data found in {level['name']} (Access Time: {level['time']}ns, Total Time: {total_time}ns)")
            found = True
            break
        else:
            highlight(level["name"], "#FF4444")  # Not found in this level

    if not found:
        output_label.config(text=f"❌ Data not found. Loaded from Disk (Access Time: 200ns, Total Time: {total_time}ns)")

    for lbl in level_labels.values():
        lbl.config(bg="#333333")


# Button
btn = tk.Button(root, text="Fetch Data", command=fetch_data, font=("Arial", 14, "bold"), bg="#00FFCC", fg="#000", width=15)
btn.pack(pady=10)


# Footer info
footer = tk.Label(root, text="Registers → Cache → RAM → Disk (Fast → Slow)", font=("Arial", 12), fg="#AAAAAA", bg="#101820")
footer.pack(side="bottom", pady=20)

root.mainloop()