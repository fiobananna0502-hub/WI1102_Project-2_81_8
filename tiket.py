# Ticketing system in python


# DICTIONARY
# The Destination Station (DS) : string
# Number of passenger (P) : integer
# Price ticket (PT) : integer
# Passenger Data (PD) : list of dictionary (bookings of the current transaction)
# Seat Configuration (SC) : dictionary, SC[time][carriage] = 4x4 seat map (list)
# Total Payment (TP) : integer
# Booking Data (BK) : list of dictionary, keys: id, name, nik, departure, destination, time, carriage, seat, price, status
# Routes (ROUTES) : dictionary, departure station -> {number: (destination, price)}
# Departure List (DEPARTURES) : dictionary, number -> departure station
# Time List (TIMES) : dictionary, number -> departure time
# Main Menu Choice (menu) : string
# Available Seats (available) : integer
# Departure Station (departure) : string
# Departure Choice (dep_choice) : string
# Destination Choice (choice) : string
# Stations From Departure (STATIONS) : dictionary
# Departure Time (time) : string
# Carriage Number (carriage) : integer
# Passenger Name (name) : string
# Passenger NIK (nik) : string
# Seat Row and Column (r, c) : integer
# Seat (seat) : tuple (r, c)
# One Booking (booking, b) : dictionary
# Booking ID Input (code) : string
# Passenger Counter (i) : integer
# Seat Map (seat_map) : list of list (4x4)
# Time / Carriage Number Input (n) : string
# Free Seats in a Carriage (free) : integer
# Continue Answer (again) : string


# DEPARTURE TIMES
TIMES = {"1": "08:00", "2": "12:00", "3": "16:00"}

# SEAT CONFIGURATION (every time and carriage has its own 4x4 seat map)
SC = {}
for t in TIMES.values():
    SC[t] = {}
    for g in (1, 2):
        SC[t][g] = [
            ["O", "O", "O", "O"],
            ["O", "O", "O", "O"],
            ["O", "O", "O", "O"],
            ["O", "O", "O", "O"]
        ]

# STATIONS AND PRICES BASED ON DEPARTURE
ROUTES = {
    "Halim (Jakarta)": {
        "1": ("Karawang", 100000),
        "2": ("Padalarang (Bandung)", 150000),
        "3": ("Tegalluar Summarecon (Bandung)", 150000)
    },
    "Karawang": {
        "1": ("Halim (Jakarta)", 100000),
        "2": ("Padalarang (Bandung)", 150000),
        "3": ("Tegalluar Summarecon (Bandung)", 150000)
    },
    "Padalarang (Bandung)": {
        "1": ("Halim (Jakarta)", 150000),
        "2": ("Karawang", 150000),
        "3": ("Tegalluar Summarecon (Bandung)", 50000)
    },
    "Tegalluar Summarecon (Bandung)": {
        "1": ("Halim (Jakarta)", 150000),
        "2": ("Karawang", 150000),
        "3": ("Padalarang (Bandung)", 50000)
    }
}

DEPARTURES = {
    "1": "Halim (Jakarta)",
    "2": "Karawang",
    "3": "Padalarang (Bandung)",
    "4": "Tegalluar Summarecon (Bandung)"
}

# ALL BOOKINGS ARE STORED HERE
BK = []


# SUBPROGRAMS

def input_nik():
    # LOOP TO INPUT NIK UNTIL IT IS EXACTLY 16 DIGITS
    while True:
        nik = input("Enter NIK (16 digits): ")
        if len(nik) == 16 and nik.isdigit():
            return nik
        print("Invalid NIK! NIK must be exactly 16 digits (numbers only).")


def choose_seat(seat_map):
    while True:
        print("\nSeat Map:")
        for row in seat_map:
            print(row)
        r = int(input("Choose row (1-4): "))
        c = int(input("Choose column (1-4): "))

        if r < 1 or r > 4 or c < 1 or c > 4:
            print("Invalid seat! Row and column must be between 1 and 4.")
            continue

        if seat_map[r - 1][c - 1] == "O":
            seat_map[r - 1][c - 1] = "X"
            return (r, c)
        else:
            print("Seat is already booked! Choose another.")


def choose_route():
    # CHOOSE DEPARTURE STATION
    print("\nChoose your departure station:")
    for key, name in DEPARTURES.items():
        print(f"{key}. {name}")

    dep_choice = ""
    while dep_choice not in DEPARTURES:
        dep_choice = input("Enter departure number: ")
        if dep_choice not in DEPARTURES:
            print("Invalid choice! Please enter a number from the list.")

    departure = DEPARTURES[dep_choice]
    print(f"Departure station: {departure}")

    # CHOOSE DESTINATION STATION
    STATIONS = ROUTES[departure]
    print("\nChoose your destination:")
    for key, (name, price) in STATIONS.items():
        print(f"{key}. {name} Rp {price:,}")

    choice = ""
    while choice not in STATIONS:
        choice = input("Enter destination number: ")
        if choice not in STATIONS:
            print("Invalid choice! Please enter a number from the list.")

    DS, PT = STATIONS[choice]
    print(f"You selected {DS}, ticket price Rp {PT:,}")
    return departure, DS, PT


def choose_schedule():
    # CHOOSE DEPARTURE TIME
    print("\nChoose your departure time:")
    for key, t in TIMES.items():
        print(f"{key}. {t}")

    n = ""
    while n not in TIMES:
        n = input("Enter time number: ")
        if n not in TIMES:
            print("Invalid choice! Please enter a number from the list.")
    time = TIMES[n]

    # CHOOSE CARRIAGE (SHOW HOW MANY SEATS ARE LEFT)
    print("\nChoose your carriage:")
    for g in SC[time]:
        free = sum(row.count("O") for row in SC[time][g])
        print(f"{g}. Carriage {g} ({free} seats available)")

    n = ""
    while not n.isdigit() or int(n) not in SC[time]:
        n = input("Enter carriage number: ")
        if not n.isdigit() or int(n) not in SC[time]:
            print("Invalid choice! Please enter a number from the list.")
    carriage = int(n)
    return time, carriage


def find_booking():
    # ASK FOR A BOOKING ID, RETURN THE BOOKING (OR None IF NOT FOUND)
    code = input("Enter Booking ID (example WH001): ").upper()
    for b in BK:
        if b["id"] == code:
            return b
    print("Booking ID not found!")
    return None


def show_menu():
    print("\n" + "=" * 40)
    print("       WHOOSH TICKETING SYSTEM")
    print("=" * 40)
    print("""
1. Book a Ticket
2. View Booking History
3. Cancel a Ticket
4. Reschedule a Ticket
""")
    print("=" * 40)


# MAIN PROGRAM
print("Welcome to whoosh")
show_menu()

while True:
    menu = input("\nEnter your choice: ")

    # 1. BOOK A TICKET
    if menu == "1":
        # CHOOSE DEPARTURE AND DESTINATION STATION
        departure, DS, PT = choose_route()

        # CHOOSE DEPARTURE TIME AND CARRIAGE
        time, carriage = choose_schedule()
        available = sum(row.count("O") for row in SC[time][carriage])
        if available == 0:
            print("Sorry, this carriage is full! Please choose another one.")
        else:
            # INPUT THE NUMBER OF PASSENGER
            P = 0
            while (P <= 0 or P > available):
                P = int(input("Enter the number of passenger: "))
                if P <= 0:
                    print("the minimum passenger is 1 please add more people")
                elif (P > available):
                    print(f"Only {available} seats are available, please reduce the passengers")

            # INITIALIZING AN EMPTY LIST TO STORE PASSENGER DATA
            PD = []

            # LOOPING BASED ON THE PASSENGERS TO INPUT DATA AND SELECT SEATS
            for i in range(P):
                print(f"\n Passenger {i + 1}")
                name = input("Enter Name: ")
                nik = input_nik()
                seat = choose_seat(SC[time][carriage])

                booking = {"id": "WH" + str(len(BK) + 1).zfill(3), "name": name, "nik": nik,
                           "departure": departure, "destination": DS,
                           "time": time, "carriage": carriage, "seat": seat,
                           "price": PT, "status": "Confirmed"}
                PD.append(booking)
                BK.append(booking)

            # CALCULATING TOTAL PAYMENT AND PRINTING THE SUMMARY TICKET
            TP = P * PT
            print("\n========== WHOOSH TICKET SUMMARY ==========\n")
            for b in PD:
                print(f"Booking ID: {b['id']}")
                print(f"Passenger: {b['name']}")
                print(f"Route: {b['departure'].split(' (')[0]} - {b['destination'].split(' (')[0]}")
                print(f"Time: {b['time']}")
                print(f"Carriage: {b['carriage']}")
                print(f"Seat: {b['seat']}")
                print("Price: Rp" + f"{b['price']:,}".replace(",", "."))
                print(f"Status: {b['status']}")
                print()
            print("TOTAL PAYMENT: Rp" + f"{TP:,}".replace(",", "."))
            print("=" * 43)
            print("Booking successful!")
            print("Thank you!")

    # 2. VIEW BOOKING HISTORY
    elif menu == "2":
        print("\n========== BOOKING HISTORY ==========\n")
        for b in BK:
            # Halim (Jakarta) -> Halim, 350000 -> Rp350.000
            print(f"Booking ID: {b['id']}")
            print(f"Passenger: {b['name']}")
            print(f"Route: {b['departure'].split(' (')[0]} - {b['destination'].split(' (')[0]}")
            print(f"Time: {b['time']}")
            print(f"Carriage: {b['carriage']}")
            print(f"Seat: {b['seat']}")
            print("Price: Rp" + f"{b['price']:,}".replace(",", "."))
            print(f"Status: {b['status']}")
            print()
        print("=" * 37)

    # 3. CANCEL A TICKET
    elif menu == "3":
        b = find_booking()
        if b is not None:
            if b["status"] == "Cancelled":
                print("This ticket is already cancelled.")
            else:
                b["status"] = "Cancelled"
                r, c = b["seat"]
                SC[b["time"]][b["carriage"]][r - 1][c - 1] = "O"
                print(f"Ticket {b['id']} has been cancelled.")

    # 4. RESCHEDULE A TICKET (CHANGE TIME, CARRIAGE AND SEAT)
    elif menu == "4":
        b = find_booking()
        if b is not None:
            if b["status"] == "Cancelled":
                print("A cancelled ticket cannot be rescheduled.")
            else:
                time, carriage = choose_schedule()
                available = sum(row.count("O") for row in SC[time][carriage])
                # THE OLD SEAT IS FREE AGAIN IF THE NEW SCHEDULE IS THE SAME
                r, c = b["seat"]
                if time == b["time"] and carriage == b["carriage"]:
                    available += 1
                if available == 0:
                    print("Sorry, this carriage is full! Reschedule failed.")
                else:
                    SC[b["time"]][b["carriage"]][r - 1][c - 1] = "O"
                    b["time"] = time
                    b["carriage"] = carriage
                    b["seat"] = choose_seat(SC[time][carriage])
                    print(f"Ticket {b['id']} has been rescheduled.")

    else:
        print("Invalid choice! Please enter 1-4.")
        continue

    # ASK WHAT TO DO NEXT (THE MENU IS SHOWN AGAIN ONLY IF THE ANSWER IS y)
    again = input("\nIs there anything else you want to do? (y/n): ").lower()
    while again != "y" and again != "n":
        again = input("Please enter y or n: ").lower()

    if again == "n":
        print("Thank you for using Whoosh!")
        break
    show_menu()
