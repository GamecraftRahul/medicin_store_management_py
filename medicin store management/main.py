from tkinter import *
from tkinter import messagebox, ttk
import mysql.connector

# ---------- DB CONNECTION ----------
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "RAHUL123",
    "database": "pharmacy_db"
}

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)

# ---------- MAIN WINDOW ----------
root = Tk()
root.title("Pharmacy Management System")
root.geometry("1000x600")
root.config(bg="#1e1e2f")

# ---------- STYLES ----------
title_font = ("Segoe UI", 22, "bold")
label_font = ("Segoe UI", 12)
entry_font = ("Segoe UI", 12)
btn_font = ("Segoe UI", 11, "bold")

# ---------- TITLE ----------
Label(root, text="💊 Drug Inventory  SYSTEM 💊",
      bg="#1e1e2f", fg="#00ffc3", font=title_font).grid(row=0, columnspan=4, pady=20)

# ---------- FUNCTIONS ----------

def additem():
    data = (entry1.get(), entry2.get(), entry3.get(), entry4.get(), entry5.get())

    if not all(data):
        messagebox.showerror("Error", "Fill all fields")
        return

    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute("INSERT INTO medicines VALUES (%s,%s,%s,%s,%s)", data)
        conn.commit()
        messagebox.showinfo("Success", "Item Added")
    except:
        messagebox.showerror("Error", "Item already exists")

    conn.close()
    clearitem()


def deleteitem():
    name = entry1.get()
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM medicines WHERE item_name=%s", (name,))
    conn.commit()

    if cur.rowcount:
        messagebox.showinfo("Success", "Deleted")
    else:
        messagebox.showinfo("Info", "Not Found")

    conn.close()
    clearitem()


def updateitem():
    data = (entry2.get(), entry3.get(), entry4.get(), entry5.get(), entry1.get())

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE medicines 
        SET price=%s, quantity=%s, category=%s, discount=%s
        WHERE item_name=%s
    """, data)

    conn.commit()

    if cur.rowcount:
        messagebox.showinfo("Success", "Updated")
    else:
        messagebox.showinfo("Info", "Not Found")

    conn.close()
    clearitem()


def searchitem():
    name = entry1.get()

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM medicines WHERE item_name=%s", (name,))
    result = cur.fetchone()
    conn.close()

    if result:
        fill_entries(result)
    else:
        messagebox.showinfo("Not Found", "Item not found")


def viewall():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM medicines")
    rows = cur.fetchall()
    conn.close()

    win = Toplevel(root)
    win.title("All Medicines")
    win.geometry("700x400")
    win.config(bg="#1e1e2f")

    style = ttk.Style()
    style.theme_use("default")
    style.configure("Treeview",
                    background="#2d2d44",
                    foreground="white",
                    rowheight=25,
                    fieldbackground="#2d2d44")

    cols = ("Item Name", "Price", "Quantity", "Category", "Discount")

    tree = ttk.Treeview(win, columns=cols, show="headings")
    tree.pack(fill=BOTH, expand=True)

    for col in cols:
        tree.heading(col, text=col)

    for row in rows:
        tree.insert("", END, values=row)


def clearitem():
    for e in [entry1, entry2, entry3, entry4, entry5]:
        e.delete(0, END)


def fill_entries(data):
    clearitem()
    entry1.insert(0, data[0])
    entry2.insert(0, data[1])
    entry3.insert(0, data[2])
    entry4.insert(0, data[3])
    entry5.insert(0, data[4])


# ---------- FORM ----------
labels = ["Item Name", "Price", "Quantity", "Category", "Discount"]
entries = []

for i, text in enumerate(labels):
    Label(root, text=text, bg="#1e1e2f", fg="white", font=label_font)\
        .grid(row=i+1, column=0, padx=20, pady=10, sticky=W)

    entry = Entry(root, font=entry_font, bg="#2d2d44", fg="white", insertbackground="white")
    entry.grid(row=i+1, column=1, padx=20, pady=10, ipadx=50)
    entries.append(entry)

entry1, entry2, entry3, entry4, entry5 = entries


# ---------- BUTTONS ----------
def styled_btn(text, cmd, color):
    return Button(root, text=text, command=cmd,
                  bg=color, fg="white", font=btn_font,
                  width=15, bd=0, cursor="hand2")

styled_btn("ADD", additem, "#28a745").grid(row=1, column=2, padx=20)
styled_btn("DELETE", deleteitem, "#dc3545").grid(row=2, column=2, padx=20)
styled_btn("UPDATE", updateitem, "#ffc107").grid(row=3, column=2, padx=20)
styled_btn("SEARCH", searchitem, "#17a2b8").grid(row=4, column=2, padx=20)
styled_btn("VIEW ALL", viewall, "#6f42c1").grid(row=5, column=2, padx=20)
styled_btn("CLEAR", clearitem, "#343a40").grid(row=6, column=2, padx=20)

root.mainloop()