import csv

with open("data/monthly_orders.csv") as f:
    rows = list(csv.DictReader(f))

first, last = rows[0], rows[-1]
growth = (int(last["orders"]) / int(first["orders"]) - 1) * 100
print(f"Orders grew from {first['orders']} to {last['orders']} ({growth:.1f}% growth)")
print(f"Average order value: Rs {first['average_order_value_rs']} -> Rs {last['average_order_value_rs']}")
print(f"Repeat customers: {first['repeat_customer_pct']}% -> {last['repeat_customer_pct']}%")
print(f"Delivery time: {first['avg_delivery_minutes']} -> {last['avg_delivery_minutes']} minutes")

with open("data/category_share.csv") as f:
    cats = list(csv.DictReader(f))
print("Top category:", max(cats, key=lambda x: int(x["share_pct"])))

with open("data/city_share.csv") as f:
    cities = list(csv.DictReader(f))
print("Top city:", max(cities, key=lambda x: int(x["order_share_pct"])))
