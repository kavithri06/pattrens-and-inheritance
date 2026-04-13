class bankaccount:
    def __init__(self, acc_num, balance):
        self.acc_num = acc_num
        self.balance = balance

    def show_info(self):
        print(f"acc_num: {self.acc_num}, balance: {self.balance}")

class savingsaccount(bankaccount):
    def __init__(self, acc_num, balance, interest_rate):
        super().__init__(acc_num, balance)
        self.interest_rate = interest_rate

    def show_savingsaccount_info(self):
        print(f"acc_num: {self.acc_num}, balance: {self.balance}, interest_rate: {self.interest_rate}")
sav=savingsaccount(93874739, 12000, 2)
sav.show_info()
sav.show_savingsaccount_info()