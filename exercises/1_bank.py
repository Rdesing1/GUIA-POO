class BankAmount:
    def __init__(self,title,balance):
        self.title = title, 
        self.balance = balance

    def show_amount(self):
        print(f'Your balance is: {self.balance} $')

    def deposit(self,money):
        while(money <= 0):
            print("You shouldn't save nevative amount. Try again: ")
            money = int(input("Amount: "))
        self.balance +=money


    def withdraw(self, money):
        while(money <=0 or money > self.balance):
            print("print You shouldn't withdraw nevative amount or Insufficient balance.")
            money = int(input("Amount: "))
        self.balance -= money


my_occount_bank = BankAmount('kevin',1000)

print("########## THIS IS YOUR BANK ############")
print('''
1) show amount
2) deposit
3) withdraw
4) exit
''')
    
while(True):
    option = int(input('enter an option: '))

    if(option < 1 or option > 4):
        print('out of range.')
        option = int(input('enter an option: '))

    if(option == 1):
        my_occount_bank.show_amount()

    if(option == 2):
        money = int(input('Amount: '))
        my_occount_bank.deposit(money)

    if(option == 3):
        money = int(input('Amount: '))
        my_occount_bank.withdraw(money)

    if(option == 4):
        print("Thanks to visit this bank.")
        break