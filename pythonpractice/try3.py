balance=10000
try:
    amount=float(input("enter the amount:"))
    if amount<=0:
        raise ValueError("amount must be positive")
    if amount>balance:
        raise ValueError("insufficent balance")
    balance-=amount
    print("remaining balance",balance)

except (ValueError,Exception) as e:
    print(e)