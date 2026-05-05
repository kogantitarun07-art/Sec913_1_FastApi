products = [
    {"Name": "Laptop", "Price": 70000},
    {"Name": "Smartphone", "Price": 30000},
    {"Name": "Tablet", "Price": 50000},
    {"Name": "Headphones", "Price": 40000}
]

min_price = int(input("Enter the minimum price: "))
max_price = int(input("Enter the maximum price: "))

# Filter products 
filtered = [p for p in products if min_price <= p["Price"] <= max_price]

# sort products by price
sorted_products = sorted(filtered, key=lambda x: x["Price"])

for p in sorted_products:
    print(p["Name"], " - $", p["Price"])