from abc import ABC,abstractmethod

class Phonepay(ABC):
    def input(self):
        print("Scan QR/mobile number you need give")
    def amount(self):
        print("Enter the amount")
    @abstractmethod
    def transaction(self):
        none
    def pin(self):
        print("Enter the pin")
    def status(self):
        print("check status")
  
class HDFC(Phonepay):
    def transaction(self):
        print("Transaction through HDFC")

class SBI(Phonepay):
    def transaction(self):
        print("Transaction through SBI")

class UNION(Phonepay):
    def transaction(self):
        print("Transaction through UNION")

user1 = HDFC()
user1.input()
user1.amount()
user1.pin()
user1.transaction()
user1.status()

user2 = SBI()
user2.input()
user2.amount()
user2.pin()
user2.transaction()
user2.status()

user3 = UNION()
user3.input()
user3.amount()
user3.pin()
user3.transaction()
user3.status()
