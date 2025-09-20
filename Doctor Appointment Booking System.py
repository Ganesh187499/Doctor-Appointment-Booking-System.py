# Doctor Appointment Booking System

appointments = []   # list to store appointments

def book_appointment():
    print("\n--- Book Appointment ---")
    name = input("Enter Patient Name: ")
    age = int(input("Enter Age: "))
    doctor = input("Enter Doctor Name: ")
    date = input("Enter Date (DD/MM/YYYY): ")
    time = input("Enter Time (HH:MM): ")

    appointment = {
        "Name": name,
        "Age": age,
        "Doctor": doctor,
        "Date": date,
        "Time": time
    }
    appointments.append(appointment)
    print("\n✅ Appointment booked successfully!")

def view_appointments():
    print("\n--- All Appointments ---")
    if not appointments:
        print("No appointments booked yet.")
    else:
        for i, app in enumerate(appointments, start=1):
            print(f"{i}. {app['Name']} ({app['Age']} yrs) → Dr.{app['Doctor']} on {app['Date']} at {app['Time']}")

def cancel_appointment():
    print("\n--- Cancel Appointment ---")
    view_appointments()
    if appointments:
        choice = int(input("Enter appointment number to cancel: "))
        if 0 < choice <= len(appointments):
            removed = appointments.pop(choice - 1)
            print(f"❌ Appointment for {removed['Name']} with Dr.{removed['Doctor']} cancelled.")
        else:
            print("Invalid choice!")

def main_menu():
    while True:
        print("\n===== Doctor Appointment System =====")
        print("1. Book Appointment")
        print("2. View Appointments")
        print("3. Cancel Appointment")
        print("4. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            book_appointment()
        elif choice == "2":
            view_appointments()
        elif choice == "3":
            cancel_appointment()
        elif choice == "4":
            print("👋 Thank you! Exiting system...")
            break
        else:
            print("Invalid choice, please try again.")

# Run the system
main_menu()
