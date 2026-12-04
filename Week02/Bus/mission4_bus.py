route = "Dhaka -> Chattogram"
total_seats = 40
remaining_seats = total_seats
ticket_price = 800

sold_tickets = 0
total_collection = 0

while True:
    print(f"\n=== Bus Ticket Counter ({route}) ===")
    print("1. Ticket katun")
    print("2. Baki seat dekhun")
    print("3. Ajker hisab")
    print("4. Counter bondho korun")

    choice = input("Option din (1-4): ")

    if choice == "1":
        if remaining_seats == 0:
            print("Houseful! Ar kono seat baki nei.")
            continue

        qty_input = input("Koyta ticket lagbe? ")
        if not qty_input.isdigit():
            print("Sothik songkha din (0-er boro purno songkha).")
            continue

        qty = int(qty_input)
        if qty <= 0:
            print("Kompokkhe 1ta ticket nite hobe.")
            continue

        if qty > remaining_seats:
            print(f"Dukhkhito, matro {remaining_seats}ta seat baki")
            continue

        passenger_type = input("Jatri kon dhoroner? (sadharo / chhatro / shishu): ")

        if passenger_type == "chhatro":
            unit_fare = ticket_price * 0.80  # 20% discount
        elif passenger_type == "shishu":
            unit_fare = ticket_price * 0.50  # 50% discount
        else:
            unit_fare = ticket_price

        subtotal = qty * unit_fare

       
        if qty >= 5:
            discount_extra = 100
        else:
            discount_extra = 0

        final_fare = subtotal - discount_extra
        if final_fare < 0:
            final_fare = 0

        remaining_seats -= qty
        sold_tickets += qty
        total_collection += final_fare

        print("\n--- Ticket Receipt ---")
        print(f"Route: {route}")
        print(f"Passenger type: {passenger_type}")
        print(f"Tickets: {qty}")
        print(f"Extra bulk discount: Tk {discount_extra}")
        print(f"Total fare: Tk {final_fare:.0f}")
        print(f"Baki seat: {remaining_seats}")

        if remaining_seats == 0:
            print("Houseful!")

    elif choice == "2":
        print(f"Baki seat: {remaining_seats}")
        if remaining_seats == 0:
            print("Houseful!")

    elif choice == "3":
        print(f"Ajker hisab -> {sold_tickets}ta ticket, Tk {total_collection:.0f}")

    elif choice == "4":
        print("\n--- Final Hisab (Counter Bondho) ---")
        print(f"Route: {route}")
        print(f"Mot bikri ticket: {sold_tickets}ta")
        print(f"Mot taka uthlo: Tk {total_collection:.0f}")
        print(f"Baki seat: {remaining_seats}")
        break

    else:
        print("Sothik option din")