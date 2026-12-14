

def order_total(order):
    total = 0
    for item in order["items"]:
        total += item["price"] * item["qty"]
    return total


def delivery_charge(district, items_total=0, free_above=None):
    if free_above is not None and items_total >= free_above:
        return 0
    if district == "Dhaka":
        return 60
    return 120