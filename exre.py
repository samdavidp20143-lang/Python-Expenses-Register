import tkinter as tk
from tkinter import messagebox, filedialog
import os
import json
from datetime import datetime

DATA_FOLDER = "dea_by_sam+david_DSC"
os.makedirs(DATA_FOLDER, exist_ok=True)

expenses = []

root = tk.Tk()
root.title("Daily Expense Register")
root.geometry("500x600")

# Header
tk.Label(
    root,
    text="Daily Expense Register",
    bg="navy",
    fg="white",
    font=("Arial", 18, "bold"),
    pady=10
).pack(fill="x")

# Expense Entry
entry_frame = tk.Frame(root)
entry_frame.pack(pady=10)

tk.Label(entry_frame, text="Expense").grid(row=0, column=0)
expense_entry = tk.Entry(entry_frame, width=25)
expense_entry.grid(row=0, column=1)

tk.Label(entry_frame, text="Amount").grid(row=1, column=0)
amount_entry = tk.Entry(entry_frame, width=25)
amount_entry.grid(row=1, column=1)

# List
listbox = tk.Listbox(root, width=50, height=15)
listbox.pack(pady=10)

total_var = tk.StringVar(value="Total ₹0")
total_label = tk.Label(
    root,
    textvariable=total_var,
    font=("Arial", 14, "bold")
)
total_label.pack()

def refresh():
    listbox.delete(0, tk.END)

    total = 0
    for item, amt in expenses:
        listbox.insert(tk.END, f"{item}    ₹{amt}")
        total += float(amt)

    total_var.set(f"Total ₹{total:.2f}")

def add_expense():
    name = expense_entry.get().strip()
    amount = amount_entry.get().strip()

    if not name or not amount:
        return

    try:
        float(amount)
    except:
        messagebox.showerror("Error", "Invalid amount")
        return

    expenses.append((name, amount))
    refresh()

    expense_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)

def end_day():
    if not expenses:
        return

    date = datetime.now().strftime("%Y-%m-%d")

    with open(
        os.path.join(DATA_FOLDER, f"{date}.json"),
        "w"
    ) as f:
        json.dump(expenses, f)

    messagebox.showinfo(
        "Saved",
        f"Day saved as {date}"
    )

    expenses.clear()
    refresh()

def open_day():
    file = filedialog.askopenfilename(
        initialdir=DATA_FOLDER,
        filetypes=[("JSON Files", "*.json")]
    )

    if not file:
        return

    expenses.clear()

    with open(file, "r") as f:
        data = json.load(f)

    expenses.extend(data)
    refresh()

def edit_day():
    open_day()

def export_excel():
    if not expenses:
        return

    file = filedialog.asksaveasfilename(
        defaultextension=".csv"
    )

    if not file:
        return

    with open(file, "w", encoding="utf-8") as f:
        f.write("Expense,Amount\n")

        for item, amt in expenses:
            f.write(f"{item},{amt}\n")

    messagebox.showinfo(
        "Exported",
        "Excel file created"
    )

tk.Button(
    root,
    text="Add",
    bg="green",
    fg="white",
    command=add_expense
).pack(fill="x", padx=10, pady=5)

tk.Button(
    root,
    text="End Day",
    bg="green",
    fg="white",
    command=end_day
).pack(fill="x", padx=10, pady=5)

tk.Button(
    root,
    text="Open Past Day",
    bg="blue",
    fg="white",
    command=open_day
).pack(fill="x", padx=10, pady=5)

tk.Button(
    root,
    text="Edit Day",
    bg="orange",
    fg="white",
    command=edit_day
).pack(fill="x", padx=10, pady=5)

tk.Button(
    root,
    text="Export Excel",
    bg="purple",
    fg="white",
    command=export_excel
).pack(fill="x", padx=10, pady=5)

root.mainloop()