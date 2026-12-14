



import datetime
import mess_utils

members = {
    "Rafi": {"meals": 0, "deposit": 0},
    "Niloy": {"meals": 0, "deposit": 0},
    "Sakib": {"meals": 0, "deposit": 0},
}

bazar_list = []


def ask_positive_number(prompt_text, is_int=False):
    while True:
        raw = input(prompt_text).strip()
        try:
            value = int(raw) if is_int else float(raw)
        except ValueError:
            print("Sothik sonkha din")
            continue
        if value <= 0:
            print("0-er beshi sonkha din")
            continue
        return value


while True:
    print("\n1. Meal jog")
    print("2. Taka joma")
    print("3. Bazar khoroch")
    print("4. Masher hisab")
    print("5. Ber hou")

    choice = input("Option beche nin (1-5): ").strip()

    if choice == "1":
        name = input("Nam: ").strip()
        if name not in members:
            print("Ei name messe keu nei")
            continue
        count = ask_positive_number("Koyta meal: ", is_int=True)
        mess_utils.add_meal(members, name, count)

    elif choice == "2":
        name = input("Nam: ").strip()
        if name not in members:
            print("Ei name messe keu nei")
            continue
        amount = ask_positive_number("Koto taka joma: ", is_int=False)
        mess_utils.add_deposit(members, name, amount)

    elif choice == "3":
        date_str = input("Tarikh (jemon 1 Dec): ").strip()
        name = input("Ke bazar koreche: ").strip()
        if name not in members:
            print("Ei name messe keu nei")
            continue
        amount = ask_positive_number("Bazar khoroch: ", is_int=False)
        mess_utils.add_bazar(members, bazar_list, date_str, name, amount)

    elif choice == "4":
        today_str = datetime.date.today().strftime("%d %b %Y")
        mess_utils.report(members, bazar_list, today_str)

    elif choice == "5":
        print("Ber howa holo.")
        break

    else:
        print("1 theke 5-er moddhe option din")