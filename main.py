from menu import Menu, MenuItem
from order import Order
from payment import CashPayment, CardPayment


class RestaurantSystem:
    def __init__(self):
        self.menu = Menu()
        self.create_menu()

    def create_menu(self):
        self.menu.add_item(MenuItem(1, "Pizza", 250))
        self.menu.add_item(MenuItem(2, "Burger", 120))
        self.menu.add_item(MenuItem(3, "Pasta", 180))

    def start(self):
        order = Order()

        while True:
            print("\n1. Show Menu")
            print("2. Add Item to Order")
            print("3. Checkout")

            try:
                choice = int(input("Enter choice: "))
            except ValueError:
                print("Invalid input")
                continue

            if choice == 1:
                self.menu.show_menu()

            elif choice == 2:
                item_id = int(input("Enter item ID: "))
                item = self.menu.find_item(item_id)

                if item:
                    order.add_item(item)
                    print("Item added successfully!")
                else:
                    print("Invalid item ID")

            elif choice == 3:
                order.show_order()
                total = order.calculate_total()

                print("\nChoose Payment Method")
                print("1. Cash")
                print("2. Card")

                pay_choice = int(input("Enter choice: "))

                if pay_choice == 1:
                    payment = CashPayment()
                else:
                    payment = CardPayment()

                payment.pay(total)
                print("Thank you! Visit again 😊")
                break


if __name__ == "__main__":
    system = RestaurantSystem()
    system.start()