balance=int(input("Enter Account No"))
withdraw=int(input("Enter Withdrawal Account No"))
if withdraw <=0:
    print("Invalid Amount>0")
elif withdraw % 100!=0:
    print("Amount must be multiply of 100")
elif withdraw > balance:
    print("Account balance is sufficient")
elif balance-withdraw<1000:
    print("Minimum balance 1000 remain")
else:
    balance= balance-withdraw
    print("Withdraw successful")
    print("Remaining balance")
             
            
