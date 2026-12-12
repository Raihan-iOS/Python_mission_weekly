

def find_duplicates(lst):
    dups = set()
    for item in lst:
        if lst.count(item) > 1:
            dups.add(item)
    return dups


def clean(lst):
    unique = list(set(lst))
    unique.sort()
    return unique


def total_guests(cards, per_card=4):
    return cards * per_card


def all_guests(*lists):
    result = set()
    for item_list in lists:
        result = result | set(item_list)
    return result

def all_guests(*lists):
    combined = set()
    for lst in lists:
        combined = combined.union(set(lst))
    return combined

#------------------ testing the functions -------------------   


bor = ["Rohim chacha", "Korim mama", "Sumi khala", "Jamal bhai", "Rohim chacha", "Nasir sir"]
kone = ["Sumi khala", "Nasir sir", "Rubi apa", "Tanvir", "Rubi apa"]
bondhu = ["Tanvir", "Sakib", "Jamal bhai"]

hall = ("Shapla community center", 25)
plate_cost = 350


print("Bor duplicate:", find_duplicates(bor))
print("Kone duplicate:", find_duplicates(kone))

print("Clean bor:", clean(bor))
print("Clean kone:", clean(kone))

bor_set = set(bor)
kone_set = set(kone)

cards = len(bor_set | kone_set)
print("Mot card:", cards)
print("Dui pokkher:", bor_set & kone_set)
print("Shudhu bor:", bor_set - kone_set)
print("Shudhu kone:", kone_set - bor_set)

name, capacity = hall

guests_4 = total_guests(cards, 4)
cost_4 = guests_4 * plate_cost
print("per_card=4 ->", guests_4, "jon |", guests_4 - capacity, "jon beshi | khoroch", cost_4)

guests_3 = total_guests(cards, 3)
cost_3 = guests_3 * plate_cost
print("per_card=3 ->", guests_3, "jon |", capacity - guests_3, "ta seat khali | khoroch", cost_3)

all_set = all_guests(bor, kone, bondhu)
print("Bonus card:", len(all_set), all_set)