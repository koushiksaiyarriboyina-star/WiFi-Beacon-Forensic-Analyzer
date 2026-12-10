import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
import hashlib
import os
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent

root = tk.Tk()
root.title("Wi-Fi Beacon Forensic Analyzer")
root.geometry("1150x750")
root.configure(bg="#0f172a")

df = pd.DataFrame()
current_file = None

def load_evidence():
    global df, current_file

    path = filedialog.askopenfilename(
        initialdir=BASE,
        filetypes=[("CSV Evidence", "*.csv")]
    )

    if not path:
        return

    try:
        data = pd.read_csv(path)

        if "Final Classification" not in data.columns:
            raise ValueError("Invalid evidence dataset")

        df = data
        current_file = Path(path)

        labels = df["Final Classification"].astype(str)
        labels = labels.str.strip().str.upper()

        total_var.set(str(len(df)))
        normal_var.set(str((labels == "NORMAL").sum()))
        anomaly_var.set(
            str((labels == "ANOMALY INDICATOR").sum())
        )

        status_var.set("Loaded: " + current_file.name)
        show_records()

    except Exception as e:
        messagebox.showerror("Error", str(e))

def show_records():
    if df.empty:
        messagebox.showwarning("Warning", "Load evidence first")
        return

    tree.delete(*tree.get_children())
    tree["columns"] = list(df.columns)

    for column in df.columns:
        tree.heading(column, text=column)
        tree.column(column, width=150, minwidth=80)

    for row in df.itertuples(index=False, name=None):
        tree.insert("", "end", values=row)

def verify_hash():
    if current_file is None:
        messagebox.showwarning("Warning", "Load evidence first")
        return

    try:
        calculated = hashlib.sha256(
            current_file.read_bytes()
        ).hexdigest()

        hash_name = current_file.stem.replace(
            "beacon_evidence_", "evidence_hash_", 1
        ) + ".txt"

        hash_path = current_file.parent / hash_name

        if not hash_path.exists():
            messagebox.showwarning(
                "Reference unavailable",
                "Calculated SHA-256:\n" + calculated +
                "\n\nOriginal hash file not found."
            )
            return

        content = hash_path.read_text(encoding="utf-8")
        match = re.search(
            r"SHA-256:\s*([a-fA-F0-9]{64})",
            content
        )

        if not match:
            raise ValueError("Reference hash not found")

        original = match.group(1).lower()

        if calculated == original:
            result = "VERIFIED - HASH MATCHED"
        else:
            result = "WARNING - HASH MISMATCH"

        messagebox.showinfo(
            "Evidence Integrity",
            result +
            "\n\nOriginal SHA-256:\n" + original +
            "\n\nCalculated SHA-256:\n" + calculated
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))

def open_folder(name):
    path = BASE / name

    if path.exists():
        os.startfile(str(path))
    else:
        messagebox.showerror("Error", "Folder not found")

def export_report():
    if df.empty:
        messagebox.showwarning("Warning", "Load evidence first")
        return

    path = filedialog.asksaveasfilename(
        initialdir=BASE,
        defaultextension=".txt",
        filetypes=[("Text Report", "*.txt")],
        initialfile="Forensic_Analysis_Report.txt"
    )

    if not path:
        return

    try:
        destination = Path(path).resolve()

        if destination == current_file.resolve():
            raise ValueError("Do not overwrite original evidence")

        if destination.exists():
            raise ValueError("Choose a new report filename")

        report = (
            "WI-FI BEACON FORENSIC ANALYSIS\n"
            "================================\n\n"
            f"Evidence File: {current_file.name}\n"
            f"Total Records: {total_var.get()}\n"
            f"Normal Records: {normal_var.get()}\n"
            f"Anomaly Indicators: {anomaly_var.get()}\n\n"
            "Classification Summary:\n"
            + df["Final Classification"].value_counts().to_string()
            + "\n\nCurrent SHA-256:\n"
            + hashlib.sha256(current_file.read_bytes()).hexdigest()
            + "\n\nAnomaly indicators are not proof of an attack.\n"
        )

        destination.write_text(report, encoding="utf-8")
        messagebox.showinfo("Success", "Report exported")

    except Exception as e:
        messagebox.showerror("Error", str(e))

# Header
tk.Label(
    root,
    text="WI-FI BEACON FORENSIC ANALYZER",
    font=("Arial", 24, "bold"),
    bg="#0f172a",
    fg="#38bdf8"
).pack(pady=(20, 5))

tk.Label(
    root,
    text="ESP32-S3 | Wireless and Network Forensics",
    font=("Arial", 12),
    bg="#0f172a",
    fg="white"
).pack(pady=5)

# Dashboard cards
total_var = tk.StringVar(value="0")
normal_var = tk.StringVar(value="0")
anomaly_var = tk.StringVar(value="0")
status_var = tk.StringVar(value="No evidence loaded")

cards = tk.Frame(root, bg="#0f172a")
cards.pack(fill="x", padx=20, pady=15)

def make_card(title, variable, color):
    frame = tk.Frame(cards, bg="#1e293b")
    frame.pack(side="left", expand=True, fill="both", padx=5)

    tk.Label(
        frame, text=title,
        font=("Arial", 12),
        bg="#1e293b", fg="white"
    ).pack(pady=(12, 2))

    tk.Label(
        frame, textvariable=variable,
        font=("Arial", 28, "bold"),
        bg="#1e293b", fg=color
    ).pack(pady=(2, 12))

make_card("TOTAL RECORDS", total_var, "#38bdf8")
make_card("NORMAL", normal_var, "#4ade80")
make_card("ANOMALY INDICATORS", anomaly_var, "#fbbf24")

# Control buttons
buttons = tk.Frame(root, bg="#0f172a")
buttons.pack(fill="x", padx=20, pady=10)

actions = [
    ("Load Evidence", load_evidence),
    ("View Records", show_records),
    ("Verify SHA-256", verify_hash),
    ("Statistical Graphs",
     lambda: open_folder("Analysis_Graphs")),
    ("ML Performance",
     lambda: open_folder("ML_Performance_Graphs")),
    ("Export Report", export_report)
]

for i, (name, command) in enumerate(actions):
    tk.Button(
        buttons,
        text=name,
        command=command,
        font=("Arial", 11, "bold"),
        bg="#2563eb",
        fg="white",
        activebackground="#1d4ed8",
        activeforeground="white",
        padx=12,
        pady=10,
        relief="flat"
    ).grid(
        row=i // 3,
        column=i % 3,
        padx=5,
        pady=5,
        sticky="ew"
    )

for i in range(3):
    buttons.columnconfigure(i, weight=1)

# Evidence table
table_frame = tk.Frame(root)
table_frame.pack(
    fill="both", expand=True,
    padx=25, pady=10
)

tree = ttk.Treeview(
    table_frame,
    show="headings"
)

vertical = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=tree.yview
)

horizontal = ttk.Scrollbar(
    table_frame,
    orient="horizontal",
    command=tree.xview
)

tree.configure(
    yscrollcommand=vertical.set,
    xscrollcommand=horizontal.set
)

vertical.pack(side="right", fill="y")
horizontal.pack(side="bottom", fill="x")
tree.pack(fill="both", expand=True)

# Status bar
tk.Label(
    root,
    textvariable=status_var,
    bg="#1e293b",
    fg="#4ade80",
    font=("Arial", 11),
    anchor="w",
    padx=15,
    pady=8
).pack(fill="x", side="bottom")

root.mainloop()