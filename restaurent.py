class Menu:
    def __init__(self):
        self.items = {
            1: ("Burger", 120),
            2: ("Pizza", 250),
            3: ("Pasta", 180),
            4: ("Sandwich", 100),
            5: ("Coffee", 80)
        }

    def display_menu(self):
        print("\n------ MENU ------")
        for key, value in self.items.items():
            print(f"{key}. {value[0]} - ₹{value[1]}")


class Order:
    def __init__(self):
        self.order_items = []

    def add_item(self, item_name, price, quantity):
        self.order_items.append((item_name, price, quantity))

    def show_order(self):
        print("\n------ YOUR ORDER ------")
        total = 0
        for item in self.order_items:
            name, price, qty = item
            item_total = price * qty
            total += item_total
            print(f"{name} x {qty} = ₹{item_total}")
        print(f"\nTotal Bill: ₹{total}")
        return total


class Restaurant:
    def __init__(self):
        self.menu = Menu()
        self.order = Order()

    def start(self):
        while True:
            self.menu.display_menu()
            try:
                choice = int(input("\nEnter item number (0 to finish): "))
                
                if choice == 0:
                    break

                if choice not in self.menu.items:
                    print("Invalid choice! Try again.")
                    continue

                quantity = int(input("Enter quantity: "))
                item_name, price = self.menu.items[choice]

                self.order.add_item(item_name, price, quantity)
                print(f"{item_name} added to order!")

            except ValueError:
                print("Please enter valid input!")

        self.order.show_order()
        print("\nThank you for visiting! 😊")


# Run the system
if __name__ == "__main__":
    restaurant = Restaurant()
    restaurant.start()