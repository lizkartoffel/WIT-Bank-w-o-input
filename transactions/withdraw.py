class withdraw:
    def __init__(self, Bank):
        self.Bank=Bank
        self.user=self.Bank.user

    def Withdraw(self):

        if self.user==None:
            return "message: user not found.." 
        else:

            if self.user["Balance"]<self.Bank.amount:
                return "Message: Insufficient Funds! Unable To Withdraw"
        
            if self.Bank.amount<250:
                return "Message: Failed Attempt.. Minimum withdraw amount (250).."
        
            self.user["Balance"]-=self.Bank.amount
            return f"Name: {self.user["Name"]} | New Balanace: {self.user["Balance"]} withdrew ({self.Bank.amount}).."