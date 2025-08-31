from Bank import Bank #no circular imports + no need for inheritance 
from transactions.transfer import transfer
from transactions.withdraw import withdraw
from transactions.deposit import deposit


class transaction_Management:

    def transaction_type(Bank):
        if Bank.method=="transfer":
            return transfer(Bank).Transfer()
        elif Bank.method=="deposit":
            return deposit(Bank).Deposit()
        elif Bank.method=="withdraw":
            return withdraw(Bank).Withdraw()
        else: return "message: unknown method.."

obj1=Bank(1500,2, "deposit")
print(transaction_Management.transaction_type(obj1))
obj2=Bank(50000,1, "withdraw")
print(transaction_Management.transaction_type(obj2))
obj3=Bank(50000,4, "withdraw")
print(transaction_Management.transaction_type(obj3))
obj4=Bank(50000,3, "withdraw")
print(transaction_Management.transaction_type(obj4))
obj5=Bank(50,2, "withdraw")
print(transaction_Management.transaction_type(obj5))


obj6=Bank(5000,2, "transfer")
res=transfer(obj6).Transfer(to_ID=3) # regular transfer
print(res)

obj7=Bank(5000,2, "transfer")
res1=transfer(obj6).Transfer(to_ID=2) #identical id's case
print(res1)

obj8=Bank(5000,5, "transfer") #source not found
res2=transfer(obj8).Transfer(to_ID=1) 
print(res2)

obj9=Bank(5000,1, "transfer") #target not found
res3=transfer(obj9).Transfer(to_ID=5) 
print(res3)