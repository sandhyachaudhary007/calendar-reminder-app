import tkinter as tk
import calendar
import json
import csv
from tkinter import messagebox
from datetime import datetime

def validate_date(year, month, date):
    if not(1 <= month <=12):
        return False
    _, max_days = calendar.monthrange(year, month)

    if not(1 <= date <= max_days):
        return False
    return True

def save_reminders():
    with open("reminders.json", "w") as file:
        json.dump(reminders, file, indent = 4)

def load_reminders():
    try:
        with open("reminders.json", "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return{}
    
def check_today_reminders():

    today = datetime.now().strftime("%Y-%m-%d")

    if today in reminders:

        messagebox.showinfo("🔔 Today's Reminder", reminders[today])
    
def refresh_reminders():

    reminder_listbox.delete(0, tk.END)

    for key in sorted(reminders.keys()):
        reminder_listbox.insert(tk.END, f"📌 {key} → {reminders[key]}")

def show_all_reminders():
    refresh_reminders()
    status_label.config(text="📋 Showing All Reminders")

def export_to_csv():
    try:
        with open("reminders.csv", "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow(["Date", "Reminder"])

            for date, reminder in reminders.items():
                writer.writerow([date, reminder])

        status_label.config(text="📤 Reminders exported successfully")

    except Exception as e:
        status_label.config(text=f"❌ Error: {e}")


def show_calendar():
    try:
        year = int(year_entry.get())
        month = int(month_entry.get())
    except ValueError:
        status_label.config(text="❌ Please enter valid numbers")
        return

    if year < 1:
        status_label.config(text="❌ Year must be positive")
        return

    if not (1 <= month <= 12):
        status_label.config(text="❌ Month must be between 1 and 12")
        return

    cal = calendar.month(year, month)

    calendar_label.config(text=cal)
    status_label.config(text="📅 Calendar Displayed")

def add_reminder():
    try:
        year = int(year_entry.get())
        month = int(month_entry.get())
        date = int(date_entry.get())

    except ValueError:
        status_label.config(text="❌ Please enter valid numbers")
        return

    reminder = reminder_entry.get()

    if reminder.strip() == "":
        status_label.config(text="❌ Reminder cannot be empty")
        return
    
    date_key = f"{year}-{month:02d}-{date:02d}"

    if not validate_date(year, month, date):
        status_label.config(text="❌ Invalid date")
        return
    
    if date_key in reminders:
        if not messagebox.askyesno("Reminder Exists", "A reminder already exists for this date. Replace it?"):
            return
    
    reminders[date_key] = reminder
    save_reminders()

    refresh_reminders()

    status_label.config(text="✅ Reminder Added Successfully!")

    year_entry.delete(0, tk.END)
    month_entry.delete(0, tk.END)
    date_entry.delete(0, tk.END)
    reminder_entry.delete(0, tk.END)

def delete_reminder():
    try:
        year = int(year_entry.get())
        month = int(month_entry.get())
        date = int(date_entry.get())

    except ValueError:
        status_label.config(text="❌ Please enter valid numbers")
        return

    date_key = f"{year}-{month:02d}-{date:02d}"

    if date_key in reminders:

        confirm = messagebox.askyesno("Delete Reminder", f"Delete reminder for {date_key}?")

        if not confirm:
            return

        del reminders[date_key]

        save_reminders()
        refresh_reminders()

        year_entry.delete(0, tk.END)
        month_entry.delete(0, tk.END)
        date_entry.delete(0, tk.END)
        reminder_entry.delete(0, tk.END)

        status_label.config(text="🗑️ Reminder Deleted")

    else:
        status_label.config(text="❌ Reminder not found")

def search_reminders():
    try:
        year = int(year_entry.get())
        month = int(month_entry.get())

    except ValueError:
        status_label.config(text="❌ Please enter valid numbers")
        return

    reminder_listbox.delete(0, tk.END)

    found = False

    for key in sorted(reminders.keys()):
        if key.startswith(f"{year}-{month:02d}"):
            reminder_listbox.insert(tk.END, f"📌 {key} → {reminders[key]}")
            found = True

    if found:
        status_label.config(text=f"🔍 Showing reminders for {month:02d}/{year}")
    else:
        reminder_listbox.insert(tk.END, "No reminder found for the specified date.")
        status_label.config(text="❌ No reminder found")

def search_by_text():

    keyword = reminder_entry.get().strip().lower()

    if keyword == "":
        status_label.config(text="❌ Enter text to search")
        return

    reminder_listbox.delete(0, tk.END)

    found = False

    for date, reminder in sorted(reminders.items()):

        if keyword in reminder.lower():

            reminder_listbox.insert(tk.END, f"📌 {date} → {reminder}")

            found = True

    if found:
        status_label.config(text=f"🔍 Results for '{keyword}'")
    else:
        status_label.config(text="❌ No matching reminders found")

def edit_reminder():
    try:
        year = int(year_entry.get())
        month = int(month_entry.get())
        date = int(date_entry.get())

    except ValueError:
        status_label.config(text="❌ Please enter valid numbers")
        return

    date_key = f"{year}-{month:02d}-{date:02d}"

    new_text = reminder_entry.get()

    if new_text.strip() == "":
        status_label.config(text="❌ Reminder cannot be empty")
        return

    if date_key in reminders:

        reminders[date_key] = new_text

        save_reminders()
        refresh_reminders()

        year_entry.delete(0, tk.END)
        month_entry.delete(0, tk.END)
        date_entry.delete(0, tk.END)
        reminder_entry.delete(0, tk.END)

        status_label.config(text="✏️ Reminder Updated")

    else:
        status_label.config(text="❌ Reminder not found")

def select_reminder(event):

    selected = reminder_listbox.curselection()

    if not selected:
        return

    item = reminder_listbox.get(selected[0])

    item = item.replace("📌 ", "")

    date_part, reminder_text = item.split(" → ")

    year, month, date = date_part.split("-")

    year_entry.delete(0, tk.END)
    year_entry.insert(0, year)

    month_entry.delete(0, tk.END)
    month_entry.insert(0, month)

    date_entry.delete(0, tk.END)
    date_entry.insert(0, date)

    reminder_entry.delete(0, tk.END)
    reminder_entry.insert(0, reminder_text)

    status_label.config(text="📌 Reminder Loaded")

def clear_fields():

    year_entry.delete(0, tk.END)
    month_entry.delete(0, tk.END)
    date_entry.delete(0, tk.END)
    reminder_entry.delete(0, tk.END)

    status_label.config(text="🧹 Fields Cleared")

reminders = load_reminders()

window = tk.Tk()

window.title("Calendar & Reminder App")
window.geometry("900x750")
window.configure(bg="#1e1e2f")

# Scrollable Canvas
canvas = tk.Canvas(window, bg="#1e1e2f", highlightthickness=0)
main_scrollbar = tk.Scrollbar(window, orient="vertical", command=canvas.yview)

scrollable_frame = tk.Frame(canvas, bg="#1e1e2f")

scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

canvas.create_window((450, 0), window=scrollable_frame, anchor="n")

canvas.configure(yscrollcommand=main_scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
main_scrollbar.pack(side="right", fill="y")

heading = tk.Label(scrollable_frame, text = "🗓️Calendar & Reminder App" , font = ("Helvetica", 24, "bold"), bg = "#1e1e2f", fg = "#ffffff")
heading.pack(pady = 10)

main_frame = tk.Frame(scrollable_frame, bg = "#2a2a40", padx = 60, pady =20, bd=2, relief = "groove")
main_frame.pack(pady = 10, anchor = "center")

year_label = tk.Label(main_frame, text = "Enter year: ", bg = "#2a2a40", fg = "white", font = ("Arial", 12))
year_label.pack()

year_entry = tk.Entry(main_frame, font = ("Arial", 12), width = 30)
year_entry.pack()

month_label = tk.Label(main_frame, text = "Enter month(1-12): ", bg =  "#2a2a40", fg = "white", font = ("Arial", 12))
month_label.pack()

month_entry = tk.Entry(main_frame, font = ("Arial", 12), width = 30)
month_entry.pack()

date_label = tk.Label(main_frame, text = "Enter date: ", bg = "#2a2a40", fg = "white", font = ("Arial", 12))
date_label.pack()

date_entry = tk.Entry(main_frame, font = ("Arial", 12), width = 30)
date_entry.pack()

reminder_label = tk.Label(main_frame, text = "Enter reminder: ", bg = "#2a2a40", fg = "white", font = ("Arial", 12))
reminder_label.pack()

reminder_entry = tk.Entry(main_frame, font = ("Arial", 12), width = 30)
reminder_entry.pack()

show_button = tk.Button(main_frame, text = "Show Calendar", command = show_calendar, font = ("Arial", 12, "bold"), bg = "#4CAF50", fg = "white", padx = 15, pady = 8,relief = "raised",  cursor = "hand2")
show_button.pack(pady = 5)

add_button = tk.Button(main_frame, text = "Add reminder", command = add_reminder, font = ("Arial", 12, "bold"), bg = "#2196F3", fg = "white", padx = 15, pady = 8, cursor = "hand2")
add_button.pack(pady = 5)

delete_button = tk.Button(main_frame, text = "Delete reminder", command = delete_reminder, font = ("Arial", 12, "bold"), bg = "#E53935", fg = "white", padx=15, pady=8, cursor = "hand2")
delete_button.pack(pady = 5)

search_button = tk.Button(main_frame, text = "Search reminders", command = search_reminders, font = ("Arial", 12, "bold"), bg = "#FF9800", fg = "white", padx = 15, pady = 8, cursor = "hand2")
search_button.pack(pady = 5)

search_text_button = tk.Button(main_frame, text="Search Text", command=search_by_text, font=("Arial", 12, "bold"), bg="#5E35B1", fg="white", padx=15, pady=8, cursor="hand2")
search_text_button.pack(pady=5)

show_all_button = tk.Button(main_frame, text="Show All", command=show_all_reminders, font=("Arial", 12, "bold"), bg="#607D8B", fg="white")
show_all_button.pack(pady = 5)

export_button = tk.Button(main_frame, text="Export CSV", command=export_to_csv, font=("Arial", 12, "bold"), bg="#00897B", fg="white", padx=15, pady=8, cursor="hand2")
export_button.pack(pady=5)

clear_button = tk.Button(main_frame, text="Clear Fields", command=clear_fields, font=("Arial", 12, "bold"), bg="#795548", fg="white", padx=15, pady=8, cursor="hand2")
clear_button.pack(pady=5)

edit_button = tk.Button(main_frame, text = "Edit reminder", command = edit_reminder, font = ("Arial", 12, "bold"), bg = "#9C27B0", fg = "white", padx = 15, pady = 8, cursor = "hand2")
edit_button.pack(pady = 5)

calendar_label = tk.Label(scrollable_frame, text = "Calendar will be displayed here", font = ("Courier New", 14, "bold"), bg = "#2a2a40", fg = "#00ffcc", padx=20, pady=15)
calendar_label.pack(pady = 25)

reminder_frame = tk.Frame(scrollable_frame, bg = "#1e1e2f")
reminder_frame.pack(pady = 20)

reminder_listbox = tk.Listbox(reminder_frame, width=65, height=10, font=("Arial", 12), bg="#34495E", fg="white", selectbackground="#1ABC9C", selectforeground="white", bd=0, highlightthickness=2, highlightbackground="#1ABC9C")
reminder_listbox.pack(side = "left")

list_scrollbar = tk.Scrollbar(reminder_frame)
list_scrollbar.pack(side = "right", fill = "y")

reminder_listbox.config(yscrollcommand = list_scrollbar.set)
list_scrollbar.config(command = reminder_listbox.yview)

reminder_listbox.bind("<<ListboxSelect>>", select_reminder)

status_label = tk.Label(scrollable_frame, text="Ready", bg="#1e1e2f", fg="lightgreen", font=("Arial", 11))
status_label.pack(pady=5)


refresh_reminders()

#check_today_reminders()

window.bind("<Return>", lambda event: add_reminder())

def _on_mousewheel(event):
    canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

canvas.bind_all("<MouseWheel>", _on_mousewheel)

window.mainloop()