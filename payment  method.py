from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def process_payment(self, amount):
        pass
    def display_message(self):
        print("Payment Processing Started")
class UPI(Payment):
    def process_payment(self, amount):
        return amount + (amount * 2 / 100)
class CreditCard(Payment):
    def process_payment(self, amount):
        return amount + (amount * 5 / 100)
class NetBanking(Payment):
    def process_payment(self, amount):
        return amount
# Creating objects
u1 = UPI()
c1 = CreditCard()
n1 = NetBanking()
amount = 1000
payments = [("UPI", u1), ("CreditCard", c1), ("NetBanking", n1)]
for name, payment in payments:
    payment.display_message()
    print(name, "Final Payment Amount:", payment.process_payment(amount))