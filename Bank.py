class Bank: 
    Users =  [
        {"Name":"Ahmed",
        "ID":1,
        "Balance":100000,
        "Email":"ahmed2002@gmail.com"},

        {"Name":"Mustafa",
        "ID":2,
        "Balance":300000,
        "Email":"mustafa1999@gmail.com"},

        {"Name":"Layla",
        "ID":3,
        "Balance":0,
        "Email":"Layla@gmail.com"}
        ]

    def __init__(self, amount, ID, method):
        self.amount=amount
        self.method=method 
        self.ID=ID
        self.user=self.find_user(ID)
    
    def find_user(self,ID):
        for i in self.Users:
            if i["ID"]== ID:
                return i
        else: return 