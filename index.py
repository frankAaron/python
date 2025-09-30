class Account:
    def __init__(self, id, name,balance):
        self.id = id
        self.name = name
        self.balance = balance
    def deposit(self,amount):
        if amount > 0:
            self.balance += amount
            return self.balance
        else:
            print('存款金额大于0')
    def withdraw(self,amount):
        if amount < self.balance:
            self.balance -= amount
            return self.balance
        else:
            print('余额不足')
    def getInfor(self):
        print('Account')

