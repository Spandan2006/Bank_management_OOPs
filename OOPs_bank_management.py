class BankAcc:
    totalAcc = 0
    accounts = {}
    def __init__(self,Name,ID,Balance):
        self.Name = Name
        self.ID = ID
        self.Balance = Balance
        BankAcc.totalAcc += 1
        BankAcc.accounts[self.ID] = self        
        print(f"Hello {self.Name}")

    def Withdrawal(self):
        money = float(input("Enter the amount: "))
        if money>self.Balance:
            print(f"Insufficient Balance. \nRemaining Balance is: ${self.Balance}")
        else:
             self.Balance -= money
             print(f"New Balance is: ${self.Balance}")    

    def Deposit(self):
        money = float(input("Enter the amount: "))
        self.Balance += money
        print(f"New Balance is: ${self.Balance}")       

    def CheckBalance(self):
        return self.Balance      


def add_details():
    for i in range(1,4):
        User_name = input(f"Enter name {i}: ")
        User_id = int(input("Enter Id: "))
        User_balance = float(input("Enter balance: "))
        BankAcc(User_name,User_id,User_balance)
    if BankAcc.totalAcc == 3:
        print("Succesfully registered! ")
    else:
        print("Error occured :/")

    CheckInfo()            

def CheckInfo():
    Cid = int(input("Type your id: "))
    
    if Cid in BankAcc.accounts:
        account = BankAcc.accounts[Cid]
        while True:    
            Option = input("1. Check Balance\n2. Withdraw\n3. Deposit\n4. Exit loop  ")
            if Option == "1":
                print(account.CheckBalance())
            elif Option == "2":
                account.Withdrawal()
            elif Option == "3":
                account.Deposit()   
            elif Option == "4":
                break  
            else:
                print("Enter valid choice") 
        
    else:
        print("Your account does not exist. Please try again.")        


user = input("employee or acc holder? ")

if user.upper() == "EMPLOYEE":
    add_details()
else:
    CheckInfo()



