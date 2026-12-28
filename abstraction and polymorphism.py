from abc import ABC

class bank(ABC):
    def interest_rate(self):
        pass

class SBI (bank):
    def interest_rate(self):
        return "9%"

class HDFC (bank):
    def interest_rate(self):
        return "10%"

class PNB (bank):
    def interest_rate(self):
        return "15%"

a1 = PNB()
print(a1.interest_rate())

a2 = HDFC()
print(a2.interest_rate())

a3 = SBI()
print(a3.interest_rate())