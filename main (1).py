import time
import random

devices = ["AC", "Fridge", "Light", "TV", "Washing Machine", "Fan"]
usage_data = {}
rate_per_unit = 6.5  # ₹ per kWh

limits = {
    "AC": 6.0,
    "Fridge": 2.5,
    "Light": 1.0,
    "TV": 3.0,
    "Washing Machine": 4.0,
    "Fan": 2.0
}

suggestions = {
    "AC": "Use AC on 24-26°C and set timer to avoid overuse.",
    "Fridge": "Avoid frequent door opening and set proper temperature.",
    "Light": "Switch off lights when not needed and use LED bulbs.",
    "TV": "Reduce screen brightness and watch for limited time.",
    "Washing Machine": "Use full loads instead of multiple small ones.",
    "Fan": "Run fan at medium speed to save energy."
}

# --- Functions ---
def enter_usage_manual():
    print("\nEnter today's energy usage (in kWh):")
    for d in devices:
        try:
            val = float(input(f"{d}: "))
        except ValueError:
            val = 0.0
        usage_data[d] = val

def generate_usage_auto():
    print("\nGenerating sample usage data...")
    time.sleep(1)
    for d in devices:
        usage_data[d] = round(random.uniform(0.5, 10.0), 2)
    print("Sample data generated.")

def show_usage_bill_and_warnings():
    if not usage_data:
        print("\nNo usage data available.")
        return

    total_usage = sum(usage_data.values())
    daily_bill = total_usage * rate_per_unit
    weekly_bill = daily_bill * 7
    monthly_bill = daily_bill * 30

    print("\n--- Device-wise Usage ---")
    for d in devices:
        val = usage_data[d]
        print(f"{d}: {val} kWh", end="")
        if val > limits[d]:
            print("  <-- WARNING: High usage")
        else:
            print()

    print(f"\nTotal Energy Used: {total_usage:.2f} kWh")
    print(f"Daily Bill: ₹{daily_bill:.2f}")
    print(f"Weekly Bill (Est.): ₹{weekly_bill:.2f}")
    print(f"Monthly Bill (Est.): ₹{monthly_bill:.2f}")

    print("\n--- Warnings ---")
    warning_found = False
    for d in devices:
        if usage_data[d] > limits[d]:
            print(f"{d} is consuming more than normal! (Limit: {limits[d]} kWh)")
            warning_found = True
    if not warning_found:
        print("No warnings. All devices are within normal usage.")

    print("\n--- Suggestions to Save Power ---")
    suggestion_found = False
    for d in devices:
        if usage_data[d] > limits[d]:
            print(f"{d}: {suggestions[d]}")
            suggestion_found = True
    if not suggestion_found:
        print("No special suggestions. Keep it up!")

def view_usage():
    if not usage_data:
        print("\nNo usage data available to view.")
        return
    print("\n--- Current Device Usage ---")
    for d in devices:
        val = usage_data.get(d, 0)
        print(f"{d}: {val} kWh")

def update_usage():
    print("\n--- Update Device Usage ---")
    device = input("Enter device name to update: ")
    if device in devices:
        try:
            val = float(input(f"Enter new usage for {device} (kWh): "))
            usage_data[device] = val
            print(f"{device} usage updated to {val} kWh")
        except ValueError:
            print("Invalid input! Usage not updated.")
    else:
        print("Device not found!")

def delete_usage():
    print("\n--- Delete Device Usage ---")
    device = input("Enter device name to delete: ")
    if device in usage_data:
        usage_data.pop(device)
        print(f"{device} usage deleted.")
    else:
        print("Device not found or no usage recorded.")

# --- Main Menu ---
while True:
    print("\n========== SMART HOME ENERGY ANALYZER ==========")
    print("1. Enter Usage Manually")
    print("2. Generate Sample Data Automatically")
    print("3. Show Usage, Bill, Warnings & Suggestions")
    print("4. View Usage")
    print("5. Update Usage")
    print("6. Delete Usage")
    print("7. Exit")
    ch = input("Enter your choice: ")

    if ch == '1':
        enter_usage_manual()
    elif ch == '2':
        generate_usage_auto()
    elif ch == '3':
        show_usage_bill_and_warnings()
    elif ch == '4':
        view_usage()
    elif ch == '5':
        update_usage()
    elif ch == '6':
        delete_usage()
    elif ch == '7':
        print("Exiting...")
        time.sleep(1)
        break
    else:
        print("Invalid choice. Try again.")