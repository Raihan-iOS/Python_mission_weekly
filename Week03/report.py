

import Week03.shop_utils as shop_utils

orders = [
    {"id": 101, "customer": "Rafi", "district": "Dhaka",
     "items": [{"name": "T-shirt", "price": 350, "qty": 2},
               {"name": "Cap", "price": 200, "qty": 1}]},
    {"id": 102, "customer": "Nila", "district": "Chattogram",
     "items": [{"name": "Panjabi", "price": 1200, "qty": 1}]},
    {"id": 103, "customer": "Rafi", "district": "Dhaka",
     "items": [{"name": "T-shirt", "price": 350, "qty": 1},
               {"name": "Panjabi", "price": 1200, "qty": 1}]},
    {"id": 104, "customer": "Tania", "district": "Sylhet",
     "items": [{"name": "Cap", "price": 200, "qty": 3}]},
    {"id": 105, "customer": "Nila", "district": "Chattogram",
     "items": [{"name": "T-shirt", "price": 350, "qty": 4}]},
]


def generate_report(orders_data, free_above=None):
    total_sales = 0
    total_delivery = 0

    product_qty = {}
    product_amount = {}
    district_sales = {}
    customer_sales = {}
    districts = set()

    biggest_order_id = None
    biggest_order_total = -1

    print("--- Order Details ---")
    for order in orders_data:
        items_cost = shop_utils.order_total(order)
        deliv = shop_utils.delivery_charge(order["district"], items_cost, free_above)
        order_total_amount = items_cost + deliv

        total_sales += items_cost
        total_delivery += deliv

        print(f"#{order['id']}: Items {items_cost} taka + Delivery {deliv} taka = {order_total_amount} taka")

        if items_cost > biggest_order_total:
            biggest_order_total = items_cost
            biggest_order_id = order["id"]

        dist = order["district"]
        districts.add(dist)
        district_sales[dist] = district_sales.get(dist, 0) + items_cost

        cust = order["customer"]
        customer_sales[cust] = customer_sales.get(cust, 0) + items_cost

        for item in order["items"]:
            p_name = item["name"]
            p_qty = item["qty"]
            p_total = item["price"] * p_qty
            product_qty[p_name] = product_qty.get(p_name, 0) + p_qty
            product_amount[p_name] = product_amount.get(p_name, 0) + p_total

    total_collected = total_sales + total_delivery

    print("\n--- Overall Summary ---")
    print(f"Mot bikri: {total_sales} taka | Delivery: {total_delivery} taka | Mot aday: {total_collected} taka")

    print("\n--- Product Sales (High to Low) ---")
    products = []
    for p_name, p_amt in product_amount.items():
        products.append((p_amt, p_name))
    products.sort(reverse=True)

    for p_amt, p_name in products:
        print(f"{p_name}: {product_qty[p_name]} ta ({p_amt} taka)")

    print("\n--- District Sales ---")
    for dist, amt in district_sales.items():
        print(f"{dist}: {amt} taka")

    best_district = None
    max_dist_amt = -1
    for dist, amt in district_sales.items():
        if amt > max_dist_amt:
            max_dist_amt = amt
            best_district = dist
    print(f"Sera district: {best_district} ({max_dist_amt} taka)")

    best_customer = None
    max_cust_amt = -1
    for cust, amt in customer_sales.items():
        if amt > max_cust_amt:
            max_cust_amt = amt
            best_customer = cust

    print(f"\nSera customer: {best_customer} ({max_cust_amt} taka)")
    print(f"Sobcheye boro order: #{biggest_order_id} ({biggest_order_total} taka)")
    print(f"Alada district ({len(districts)} ta): {districts}")


print("=== Standard Report ===")
generate_report(orders)

print("\n=== Bonus Report (1500+ takay free delivery) ===")
generate_report(orders, free_above=1500)