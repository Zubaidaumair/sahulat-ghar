import tkinter as tk

root = tk.Tk()
root.title("Sahulat Ghar - Dashboard")
root.geometry("900x600")
root.configure(bg="#F2F4F7")

# Header
header = tk.Frame(root, bg="white", height=70)
header.pack(fill="x")
tk.Label(header, text="Sahulat Ghar", font=("Arial", 20, "bold"), bg="white", fg="#0A8A5A").pack(side="left", padx=20, pady=15)
tk.Label(header, text="Dashboard", font=("Arial", 14), bg="white", fg="gray").pack(side="left", padx=10)

# Dashboard Title
tk.Label(root, text="Dashboard", font=("Arial", 18, "bold"), bg="#F2F4F7").pack(anchor="w", padx=20, pady=15)
tk.Label(root, text="Welcome back, Admin! Here's what's happening today.", font=("Arial", 11), bg="#F2F4F7", fg="gray").pack(anchor="w", padx=20)

# Cards
cards = tk.Frame(root, bg="#F2F4F7")
cards.pack(fill="x", padx=20, pady=15)

def make_card(title, value, subtitle):
    f = tk.Frame(cards, bg="white", width=250, height=110, highlightbackground="#DDDDDD", highlightthickness=1)
    f.pack(side="left", padx=10)
    f.pack_propagate(False)
    tk.Label(f, text=title, font=("Arial", 11), bg="white", fg="gray").pack(anchor="w", padx=15, pady=(12, 0))
    tk.Label(f, text=value, font=("Arial", 20, "bold"), bg="white").pack(anchor="w", padx=15)
    tk.Label(f, text=subtitle, font=("Arial", 10), bg="white", fg="gray").pack(anchor="w", padx=15)

make_card("Total Bookings", "1", "↑ 12% from last month")
make_card("Total Earning", "PKR 2200", "↑ 8% from last month")
make_card("Services", "9", "Active services")

# Recent Bookings
tk.Label(root, text="Recent Bookings", font=("Arial", 14, "bold"), bg="#F2F4F7").pack(anchor="w", padx=20, pady=10)
box = tk.Frame(root, bg="white", highlightbackground="#DDDDDD", highlightthickness=1)
box.pack(fill="x", padx=20, pady=5)
tk.Label(box, text="Customer: Umair  |  Service: AC Service  |  Status: Completed", font=("Arial", 11), bg="white").pack(padx=15, pady=15, anchor="w")

# New Booking Function
def open_booking():
    win = tk.Toplevel(root)
    win.title("New Booking")
    win.geometry("400x380")
    win.configure(bg="white")
    tk.Label(win, text="New Booking", font=("Arial", 16, "bold"), bg="white").pack(pady=15)
    tk.Label(win, text="Customer Name", bg="white").pack()
    tk.Entry(win, width=35).pack(pady=5)
    tk.Label(win, text="Phone Number", bg="white").pack()
    tk.Entry(win, width=35).pack(pady=5)
    tk.Label(win, text="Service", bg="white").pack()
    tk.Entry(win, width=35).pack(pady=5)
    tk.Label(win, text="Address", bg="white").pack()
    tk.Entry(win, width=35).pack(pady=5)
    tk.Button(win, text="Save Booking", bg="#0A8A5A", fg="white", font=("Arial", 12, "bold"), width=20, command=lambda: win.destroy()).pack(pady=20)

# New Booking Button
tk.Button(root, text="+ New Booking", bg="#0A8A5A", fg="white", font=("Arial", 12, "bold"), width=20, pady=5, relief="flat", command=open_booking).pack(pady=10)

root.mainloop()