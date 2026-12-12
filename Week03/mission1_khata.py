

def add_due(khata, name, amount):
    if amount <= 0:
        return "Takar poriman 0 er beshi hote hobe"
    khata[name] = khata.get(name, 0) + amount
    return khata[name]


def add_many(khata, *entries):
    results = []
    for name, amount in entries:
        results.append(add_due(khata, name, amount))
    return results


def pay(khata, name, amount=None):
    if name not in khata:
        return "Ei name kono baki nei"

    due = khata[name]

    if amount is None:
        del khata[name]
        return 0

    if amount <= 0:
        return "Takar poriman 0 er beshi hote hobe"

    if amount >= due:
        del khata[name]
        return amount - due

    khata[name] -= amount
    return 0


def total_due(khata):
    return sum(khata.values())


def top_duer(khata):
    if not khata:
        return None

    top_name = None
    max_due = -1

    for name, due in khata.items():
        if due > max_due:
            max_due = due
            top_name = name

    return (top_name, max_due)


def report(khata):
    if not khata:
        print("Kono baki nei")
        return

    print("--- Bakir khata ---")
    for name, due in khata.items():
        print(f"{name}: {due} taka")
    print(f"Mot baki: {total_due(khata)} taka")


#------------------ testing the functions -------------------

khata = {}

add_due(khata, "Rohim", 500)
add_due(khata, "Korim", 1200)
add_due(khata, "Rohim", 300)
add_due(khata, "Sumi", 450)

print("Mot baki:", total_due(khata))
print("Sobcheye beshi:", top_duer(khata))

print("Korim 700 ferot:", pay(khata, "Korim", 700))
print("Sumi puro shodh:", pay(khata, "Sumi"))
print("Rohim 1000 ferot:", pay(khata, "Rohim", 1000))

print("Ekhon khata:", khata)
print("Mot baki:", total_due(khata))

print(pay(khata, "Jamal", 100))
print(add_due(khata, "Rohim", -50))