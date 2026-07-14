class BankAccount:
    def __init__(self, account_number, holder_name, balance):
        self.account_number = account_number
        self.holder_name = holder_name
        self.balance = balance
    def display_details(self):
        print("\n----- Account Details -----")
        print("Account Number:", self.account_number)
        print("Account Holder:", self.holder_name)
        print("Balance:", self.balance)
class SavingsAccount(BankAccount):
    def add_interest(self, rate):
        interest = self.balance * rate / 100
        self.balance += interest
        print("Interest Added:", interest)
        print("Updated Balance:", self.balance)
class CurrentAccount(BankAccount):
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawal Successful")
            print("Remaining Balance:", self.balance)
        else:
            print("Insufficient Balance")
class LoanAccount(BankAccount):
    def calculate_emi(self, loan_amount, years):
        rate = 8
        interest = (loan_amount * rate * years) / 100
        total = loan_amount + interest
        emi = total / (years * 12)
        print("Loan Amount:", loan_amount)
        print("Total Interest:", interest)
        print("Monthly EMI:", round(emi, 2))
s1 = SavingsAccount("SB101", "Gowri", 50000)
s1.display_details()
s1.add_interest(5)
c1 = CurrentAccount("CA201", "Rahul", 30000)
c1.display_details()
c1.withdraw(8000)
l1 = LoanAccount("LN301", "Priya", 0)
l1.display_details()
l1.calculate_emi(500000, 5)
        
