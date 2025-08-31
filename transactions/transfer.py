class transfer:
    def __init__(self, Bank):
        self.Bank=Bank
        self.from_user=self.Bank.user #jst to make it clearer

    def Transfer(self, to_ID):

        to_user=self.Bank.find_user(to_ID)

        if self.from_user==None:
            return "Message: Source ID Not Found.." 
        
        if to_user==None:
            return "Message: Target ID Not Found.." 

        if self.from_user==to_user:
            return "Message: ID's cant be identical"

        if self.from_user["Balance"]<self.Bank.amount:
            return "Message: Insufficient Funds! Cannot Transfer"
        
        self.from_user["Balance"]-=self.Bank.amount
        to_user["Balance"]+=self.Bank.amount

        return f"Transfer Done! From User {self.from_user["Name"]} (new balance : {self.from_user["Balance"]}) To {to_user["Name"]} (new balance : {to_user["Balance"]})" 