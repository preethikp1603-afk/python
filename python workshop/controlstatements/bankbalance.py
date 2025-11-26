balance=10000
amount=int(input("enter a amount"))
if(amount>balance):
    print("you have insufficient balance")
else:
    print("your amount has been debited")
    balance=amount
    print(f"your name balace{balance}")
balance = 100000

amount = int(input("Enter amount: "))

# take type from user
t = input("Enter type (credit/debit): ").lower()

if t == "debit":
    if amount <= balance:
        print("Amount successfully debited:", amount)
        balance -= amount
        print("New balance:", balance)
    else:
        print("Insufficient balance")
elif t == "credit":
    balance += amount
    print("Amount successfully credited:", amount)
    print("New balance:", balance)
else:
    print("Invalid transaction type")