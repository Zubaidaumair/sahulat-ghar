# Sahulat - Booking Cost Estimator
# Batch 16 - AI&DS Basic - FemHack 2026
# AI Tool Used: Meta AI - for help, code khud samajh kar likha hai

import csv
import os

FILE = "bookings.csv"

# PKR Price Ranges - Sahulat Data Pack se
SERVICES = {
    "1": ("Plumber", 800, 1500),
    "2": ("Electrician", 1000, 2000),
    "3": ("AC Service", 1500, 3000),
    "4": ("Tutoring", 5000, 12000),
    "5": ("Doctor Appointment", 1500, 4000),
}

AREAS = {
    "1": ("Gulshan-e-Iqbal", 0),
    "2": ("North Nazimabad", 200),
    "3": ("Clifton", 500),
    "4": ("Malir", 300),
    "5": ("Korangi", 300),
}

def load_bookings():
    bookings = []
    if not os.path.exists(FILE):
        return bookings
    try:
        with open(FILE, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                bookings.append(row)
    except Exception as e:
        print(f"File parhne me masla: {e}")
    return bookings

def save_bookings(bookings):
    try:
        with open(FILE, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=["Name","Service","Area","Base_PKR","Travel_PKR","Urgent_PKR","Total_PKR"])
            writer.writeheader()
            for b in bookings:
                writer.writerow(b)
        print("Data CSV me save ho gaya!")
    except Exception as e:
        print(f"Save me masla: {e}")

def calculate_cost(service_key, area_key, urgent):
    # Returns base, travel, urgent_fee, total
    _, low, high = SERVICES[service_key]
    base = (low + high) // 2  # average price
    _, travel = AREAS[area_key]
    urgent_fee = 500 if urgent == "yes" else 0
    total = base + travel + urgent_fee
    return base, travel, urgent_fee, total

def cancellation_fee(total):
    # Late cancellation = 20% fee - Policy ke mutabiq
    return int(total * 0.20)

def add_booking(bookings):
    print("\n--- Nayi Booking ---")
    name = input("Apna naam likhen: ").strip()
    if not name:
        print("Error: Naam khali nahi ho sakta!")
        return

    print("\nServices:")
    for k, (s, low, high) in SERVICES.items():
        print(f"{k}. {s} - PKR {low}-{high}")
    s_key = input("Service number chunen (1-5): ").strip()
    if s_key not in SERVICES:
        print("Error: Ghalat service number!")
        return

    print("\nAreas:")
    for k, (a, fee) in AREAS.items():
        print(f"{k}. {a} - Travel PKR {fee}")
    a_key = input("Area number chunen (1-5): ").strip()
    if a_key not in AREAS:
        print("Error: Ghalat area number!")
        return

    urgent = input("Urgent booking hai? (yes/no): ").strip().lower()
    if urgent not in ["yes", "no"]:
        print("Error: Sirf yes ya no likhen!")
        return

    base, travel, urgent_fee, total = calculate_cost(s_key, a_key, urgent)
    print(f"\nBase: PKR {base} | Travel: PKR {travel} | Urgent: PKR {urgent_fee}")
    print(f"TOTAL ESTIMATE: PKR {total}")
    print(f"Agar late cancel kiya to fee hogi: PKR {cancellation_fee(total)}")

    bookings.append({
        "Name": name,
        "Service": SERVICES[s_key][0],
        "Area": AREAS[a_key][0],
        "Base_PKR": base,
        "Travel_PKR": travel,
        "Urgent_PKR": urgent_fee,
        "Total_PKR": total
    })
    save_bookings(bookings)

def view_bookings(bookings):
    print("\n--- Sab Bookings ---")
    if not bookings:
        print("Abhi koi booking nahi hai.")
        return
    for i, b in enumerate(bookings, 1):
        print(f"{i}. {b['Name']} | {b['Service']} | {b['Area']} | Total PKR {b['Total_PKR']}")

def main():
    bookings = load_bookings()
    print("=== Sahulat - Booking Cost Estimator ===")
    while True:
        print("\n1. Add Booking")
        print("2. View Bookings")
        print("3. Exit")
        choice = input("Apna choice likhen (1-3): ").strip()
        if choice == "1":
            add_booking(bookings)
        elif choice == "2":
            view_bookings(bookings)
        elif choice == "3":
            save_bookings(bookings)
            print("Shukriya! Sahulat istemal karne ka.")
            break
        else:
            print("Error: Sirf 1, 2 ya 3 likhen!")

if __name__ == "__main__":
    main()