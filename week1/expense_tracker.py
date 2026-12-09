expenses = []

def add_expense(description,amount):
    expenses.append((description,amount))
    print(f"Expense {description} added with amount {amount}")

def calc_expense():
    total = sum(i[1] for i in expenses)
    print(f"The total expense of all the items is {total}")

def display_expenses():
    for exp in expenses:
        print(f"Expense :{exp[0]}\nAmount :{exp[1]}")

while True:
    print("")
    print("Expense Tracker\n")
    print("1.Add expense\n2.View Expense\n"
          "3.View Total Expense\nType 0 to exit")
    inp = int(input())
    if inp == 0:
        print("Exiting...")
        break
    elif inp == 1:
        try:
            desc  = input("Enter the description :")
            amt = float(input("Enter the amount :"))
            if amt <= 0:
                raise ValueError("Amount must be a positive number.....")
            add_expense(desc,amt)
        except Exception as e:
            print(e)

    elif inp == 2:
        display_expenses()

    elif inp == 3:
        calc_expense()

    else:
        print("Please enter a valid option......")