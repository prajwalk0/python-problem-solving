# Problem 5 : Product Inventory Analysis

products = [
    {"name": "Laptop", "price": 85000, "stock": 5, "active": True},
    {"name": "Mouse", "price": 1500, "stock": 0, "active": True},
    {"name": "Keyboard", "price": 3500, "stock": 12, "active": False},
    {"name": "Monitor", "price": 25000, "stock": 8, "active": True},
    {"name": "Headphones", "price": 5000, "stock": 15, "active": True},
    {"name": "Tablet", "price": 45000, "stock": 0, "active": False},
    {"name": "Printer", "price": 18000, "stock": 3, "active": True},
    {"name": "Webcam", "price": 4000, "stock": 7, "active": True}
]

## list comprehension

# 1. Extract all the names of all active products.
active_products_name =[
    product["name"]
    for product in products
    if product["active"]
]
print("The names of all active products:", active_products_name)

# 2. Extract the names of active products that are in stock and cost less than 10,000.
active_products_stock = [
    product["name"]
    for product in products
    if product["active"] and product["price"] < 10000 and product["stock"]
]
print("The names of active products that are in stock ad cost less than 10K :", active_products_stock)

# 3. Extract the names of all out-of-stock products, regardless of their active status.
finished_products = [
    product["name"]
    for product in products
    if not product["stock"]
]
print("The names of all out of stock products are:", finished_products)

## -----------Dictionary comprehension---------------
print("----------------------------------------------------------------------------------")

# 4. Map each product's name to its total inventory value (price × stock).
products_name_value = {
    product["name"] : product["price"] * product["stock"]
    for product in products
}
print("Mapped product's name to its total inventory are:", products_name_value)

# 5. Map active products that are in stock to their prices after a 15% discount.
products_in_stock = {
    product["name"]: round(product["price"]*0.85, 2)
    for product in products
    if product["active"] and product["stock"]
}
print("Active products in stock mapped to their discounted prices : ", products_in_stock)

# 6. Map every product's name to its stock classification.
#      - "Out of Stock" if stock is zero.
#      - "Low Stock" if stock is between 1 and 5 inclusive.
#      - "Available" if stock is greater than 5.

stock_classification = {
    product["name"] : (
        "Out of stock" if not product["stock"] 
        else "Low Stock" if 1 <= product["stock"] <=5 
        else "Available")
    for product in products
}

print("Mapping every product's name to its classification:", stock_classification)