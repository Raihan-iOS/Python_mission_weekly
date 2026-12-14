


def add_meal(members, name, count):
    if name not in members:
        return "Ei name messe keu nei"
    if count <= 0:
        return "Sonkha 0-er beshi hote hobe"
    members[name]["meals"] += count
    return members[name]["meals"]


def add_deposit(members, name, amount):
    if name not in members:
        return "Ei name messe keu nei"
    if amount <= 0:
        return "Takar poriman 0-er beshi hote hobe"
    members[name]["deposit"] += amount
    return members[name]["deposit"]


def add_bazar(members, bazar_list, date_str, name, amount):
    if name not in members:
        return "Ei name messe keu nei"
    if amount <= 0:
        return "Takar poriman 0-er beshi hote hobe"
    bazar_list.append((date_str, name, amount))
    return amount


def total_meals(members):
    total = 0
    for info in members.values():
        total += info["meals"]
    return total


def total_deposit(members):
    total = 0
    for info in members.values():
        total += info["deposit"]
    return total


def total_bazar(bazar_list):
    total = 0
    for _, _, amount in bazar_list:
        total += amount
    return total


def meal_rate(members, bazar_list):
    meals = total_meals(members)
    if meals == 0:
        return None
    return total_bazar(bazar_list) / meals


def top_bazar_buyer(bazar_list):
    if not bazar_list:
        return None

    bazar_by_person = {}
    for _, name, amount in bazar_list:
        bazar_by_person[name] = bazar_by_person.get(name, 0) + amount

    top_name = None
    max_amount = -1
    for name, amt in bazar_by_person.items():
        if amt > max_amount:
            max_amount = amt
            top_name = name

    return (top_name, max_amount)


def report(members, bazar_list, today_str):
    meals = total_meals(members)
    if meals == 0:
        print("Ekhono kono meal jog hoyni")
        return

    bazar = total_bazar(bazar_list)
    rate = meal_rate(members, bazar_list)
    deposits = total_deposit(members)
    fund_left = deposits - bazar

    print(f"\n=== Masher hisab ({today_str}) ===")
    print(f"Mot bazar {bazar} taka | Meal rate {rate:.2f} taka")

    for name, info in members.items():
        cost = info["meals"] * rate
        balance = info["deposit"] - cost
        if balance > 0:
            status = f"{balance:.0f} taka ferot pabe"
        elif balance < 0:
            status = f"{abs(balance):.0f} taka dite hobe"
        else:
            status = "Hisab soman"
        print(f"{name}: khoroch {cost:.0f} taka -> {status}")

    print(f"Messer fund-e baki ache {fund_left:.0f} taka")

    top_buyer = top_bazar_buyer(bazar_list)
    if top_buyer:
        print(f"Sobcheye beshi bazar koreche: {top_buyer[0]} ({top_buyer[1]} taka)")