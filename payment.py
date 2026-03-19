class Payment:
    def pay(self, amount):
        pass


class CashPayment(Payment):
    def pay(self, amount):
        print("Paid ₹", amount, "using Cash")


class CardPayment(Payment):
    def pay(self, amount):
        print("Paid ₹", amount, "using Card")