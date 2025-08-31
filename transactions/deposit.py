class deposit:
    def __init__(self, Bank):
        self.Bank=Bank
        self.user=self.Bank.user

        
    def Deposit(self):

        if self.user==None:
            return "message: user not found.."

        if self.Bank.amount<250:
            return "Message: Failed Attempt.. Minimum deposit amount (250).."
       
        self.user["Balance"]+=self.Bank.amount
        return f"Name: {self.user["Name"]} | New Balanace: {self.user["Balance"]} Deposited ({self.Bank.amount}).."
