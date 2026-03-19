class MenuItem:
    def __init__(self, item_id, name, price):
        self.item_id = item_id
        self.name = name
        self.__price = price

    def get_price(self):
        return self.__price

    def display(self):
        print(f"{self.item_id}. {self.name} - ₹{self.__price}")


class Menu:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def show_menu(self):
        for item in self.items:
            item.display()

    def find_item(self, item_id):
        for item in self.items:
            if item.item_id == item_id:
                return item
        return None