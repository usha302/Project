class Order:
    def __init__(self):
        self.order_items = []

    def add_item(self, item):
        self.order_items.append(item)

    def calculate_total(self):
        total = 0
        for item in self.order_items:
            total += item.get_price()
        return total

    def show_order(self):
        print("\nYour Order:")
        for item in self.order_items:
            print(item.name)
        print("Total Bill: ₹", self.calculate_total())