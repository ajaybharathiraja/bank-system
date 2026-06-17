class bank :
    def __init__(self,name,age):
        self.name = name 
        self.age = age
        self.balance = 0
    def deposit(self,amount):
        self.amount = amount
        self.balance += amount
        print("deposited",self.balance)
    def withdraw(self,amount):
        self.amount = amount
        if self.amount <= self.balance :
            self.balance -= self.amount
            print("withdraw",self.balance)
        else:
            print("error")
   
    def display(self):
        print("name of the holder : ",self.name)
        print("age of the holder : ",self.age)
        print("balance is : ",self.balance)

while True:
    print("================")
    print("1 - creat acc")
    print("2 - deposite")
    print("3 - withdraw") 
    print("4 - display")
    print("=================")
    n = int(input("enter the number to show : "))
    if n == 1 :
        name = input("enter the name : ")
        age = int (input("enter the age : " ))
        if age >=18:
            print("account is created")
        else:
            print("inavil age ")
        account = bank(name,age)
    elif n == 2 :
        amount = float(input("enter the amount : "))
        account.deposit(amount)
    elif n == 3 :
        amount = float(input("enter the amount : "))
        account.withdraw(amount)
    elif n == 4 :
        account.display()
    else:
        print("exiting")
