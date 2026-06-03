import calendar
import json

def show_calendar(year, month):
    cal = calendar.month(year, month)
    print("\n")
    print(cal)

def validate_date(year, month, date):
    if not (1 <= month <=12):
        return False
    _, max_days = calendar.monthrange(year, month)

    if not (1 <= date <= max_days):
        return False
    
    return True

def get_date_input():
    year = int(input("Enter year: "))
    month = int(input("Enter month(1-12): "))
    date = int(input("Enter date: "))

    if not validate_date(year,month, date):
        print("Invalid date")
        return None
    return year, month, date

def add_reminder(reminders):
    data_data = get_date_input()
    if data_data is None:
        return
    year, month, date = data_data

    reminder = input("Enter reminder: ")

    date_key = f"{year}-{month:02d}-{date:02d}"

    reminders[date_key] = reminder

    save_reminders(reminders)

    print("Reminder added successfully!")

def show_menu():
    print("\n------Calendar & Reminder App------")
    print("1. Show Calendar")
    print("2. Add reminder")
    print("3. View reminders")
    print("4. Search reminders by month")
    print("5. Edit reminder")
    print("6. Delete reminder")
    print("7. Exit")

def view_reminders(reminders):
    if not reminders:
        print("No reminders found.")
    else:
        print("\nYour Reminders: ")

        for date, reminder in reminders.items():
            print(f"{date} : {reminder}")

def search_reminders(reminders):
    year = int(input("Enter year: "))
    month = int(input("Enter month(1-12): "))

    found = False

    for date_key, reminder in reminders.items():
        if date_key.startswith(f"{year}-{month:02d}"):
            print(f"{date_key} : {reminder}")

            found = True

    if not found:
        print("No reminders found for the given month.")

def edit_reminder(reminders):
    data_data = get_date_input()
    if data_data is None:
        return
    year, month, date = data_data
    
    date_key = f"{year}-{month:02d}-{date:02d}"

    if date_key in reminders:
        print(f"Current reminder: {reminders[date_key]}")
        new_reminder = input("Enter new reminder: ")
        reminders[date_key] = new_reminder
        save_reminders(reminders)
        print("Reminder updated successfully!")
    else:
        print("No reminder found for the given date.")

def delete_reminder(reminders):
    data_data = get_date_input()
    if data_data is None:
        return
    year, month, date = data_data

    date_key = f"{year}-{month:02d}-{date:02d}"

    if date_key in reminders:
        del reminders[date_key]
        save_reminders(reminders)
        print("Reminder deleted successfully!")
    else:
        print("No reminder found for the given date.")

def save_reminders(reminders):

    with open("reminders.json", "w") as file:
        json.dump(reminders, file)

def load_reminders():
    try:
        with open("reminders.json", "r") as file:
            return json.load(file)
        
    except (FileNotFoundError, json.JSONDecodeError):
        return {}
    
reminders = load_reminders()


try:
    while True:
        
        show_menu()
        
        choice = input("Enter Choice: ")
        
        if choice == "1":
            year = int(input("Enter year: "))
            month = int(input("Enter month(1-12): "))
            
            if 1 <= month <= 12:
                show_calendar(year, month)
            else:
                print("Invalid month")

        elif choice == "2":
            add_reminder(reminders)

        elif choice == "3":
            view_reminders(reminders)

        elif choice == "4":
            search_reminders(reminders)

        elif choice == "5":
            edit_reminder(reminders)

        elif choice == "6":
            delete_reminder(reminders)

        elif choice == "7":
            print("GoodBye!")
            break

        else:
            print("Invalid choice")

except ValueError:
    print("please enter numbers only")

