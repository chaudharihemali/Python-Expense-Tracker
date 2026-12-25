expense=[]
def menu():
    print("-----EXPENSE TRACKER------")
    print("1. Add Expense")
    print("2. View Expense")
    print("3. Total Expense")
    print("4. Exit")
while True:
    menu()
    choice=input("Enter your choice: ")
    if choice=="1":
        amount=int(input("Enter Amount: "))
        expense.append(amount)
        print("Amount Added", expense)
    elif choice=="2":
        for expenses in expense:
            print(expenses)
    elif choice=="3":
        print("Total expense", sum(expense))
    elif choice=="4":
        print("Goodbye")
        break
    else:
        print("Invalid")