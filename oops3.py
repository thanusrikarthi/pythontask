from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def process_payment(self,amount):
        pass
    def display_message(self):
        print ("Payment Processing Started")

class UPI(Payment):

    def process_payment(self, amount):
        self.display_message()
        total = amount + (amount * 0.02)
        print("UPI payment:" , total)

class CreditCard(Payment):

    def process_payment(self, amount):
        self.display_message()
        total = amount + (amount * 0.05)
        print("Credit Card Payment:", total)

class NetBanking(Payment):

    def process_payment(self, amount):
        self.display_message()
        total = amount
        print("Net Banking Payment:", total)       

p1 = UPI()
p2 = CreditCard()
p3 = NetBanking()    

payments = [p1,p2,p3]

for p in payments:
    p.process_payment(1000)
    print()
