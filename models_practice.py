import json


class Order:
    def __init__(self, customer, item, quantity, price):
        self.customer = customer
        self.item = item
        self.quantity = quantity
        self.price = price

    def total(self):
        if not self.can_order():
            raise ValueError("Invalid order! Quantity must be between 1 and 10.")
        return self.quantity * self.price

    def can_order(self):
        return 1 <= self.quantity <= 10

    def __str__(self):
        return (
            f"Customer: {self.customer}, "
            f"Item: {self.item}, "
            f"Quantity: {self.quantity}, "
            f"Price: PHP {self.price:.2f}, "
            f"Total: PHP {self.total():.2f}"
        )

    def to_dict(self):
        return {
            "customer": self.customer,
            "item": self.item,
            "quantity": self.quantity,
            "price": self.price,
            "total": self.total()
        }


orders = [
    Order("Ian", "Notebook", 2, 45.00),
    Order("Khalid", "Ballpen", 5, 15.00),
    Order("Kurt", "Folder", 3, 25.00),
    Order("Carl", "Yellow Pad", 4, 35.00)
]


print("===== ORDER LIST =====")

for order in orders:
    print(f"\n{order}")
    print(f"Dictionary: {order.to_dict()}")


print("\n===== RULE TESTING =====")

valid_order = Order("Anna", "Pencil", 5, 10.00)

print("\nValid Order:")
print(f"Can order: {valid_order.can_order()}")
print(f"Total: PHP {valid_order.total():.2f}")


invalid_order = Order("Peter", "Notebook", 15, 45.00)

print("\nInvalid Order:")
print(f"Can order: {invalid_order.can_order()}")

try:
    print(f"Total: PHP {invalid_order.total():.2f}")
except ValueError as error:
    print(error)

selected_orders = orders[:3]

order_data = [order.to_dict() for order in selected_orders]

with open("data.json", "w") as file:
    json.dump(order_data, file, indent=4)

print("\n===== SAVED TO JSON =====")
print("Three orders successfully saved to data.json")

with open("data.json", "r") as file:
    loaded_data = json.load(file)

loaded_orders = [
    Order(
        data["customer"],
        data["item"],
        data["quantity"],
        data["price"]
    )
    for data in loaded_data
]

print("\n===== LOADED FROM JSON =====")

for order in loaded_orders:
    print(order)


# ===== CHALLENGE TASK: INHERITANCE =====
class RushOrder(Order):
    def __init__(self, customer, item, quantity, price, rush_fee=50.00):
        super().__init__(customer, item, quantity, price)
        self.rush_fee = rush_fee

    def total(self):
        return super().total() + self.rush_fee

    def to_dict(self):
        data = super().to_dict()
        data["rush_fee"] = self.rush_fee
        return data


print("\n===== RUSH ORDER CHALLENGE =====")

rush_order = RushOrder("Ian", "Binding Set", 2, 120.00, rush_fee=50.00)
print(rush_order)
print(f"Rush Fee: PHP {rush_order.rush_fee:.2f}")
print(f"Dictionary: {rush_order.to_dict()}")