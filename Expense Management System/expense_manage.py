#This function is the print screen where user can choose a choice
def display_menu():
    print("================================")
    print("EXPENSE MANAGEMENT SYSTEM")
    print("================================")
    print("1. Add expense")
    print("2. View all expenses")
    print("3. Calculate total expenses")
    print("4. View highest expense")
    print("5. View budget summary")
    print("6. Exit")
    choice = int(input("Enter your choice: ")) #user select a choice
    return choice 

#This fuction is where user enters all the expenses
expenses = []
def add_expenses(expenses):
    name = input("Enter the expense name: ")
    category = input("Enter the expense category: ")
    amount = float(input("Enter the amount: "))
    user_expenses = {"name" : name,
                     "category" : category,
                     "amount" : amount} #This is users expenses
    expenses.append(user_expenses) #expense dic added to the list
    print("Expenses added sucessfully")

#user can view the list of all expenses
def view_expenses(expenses):
    if len(expenses) == 0:
        print("No expenses recorded yet")
    for i in expenses:
        print("Name:",i["name"])
        print("Category: ",i["category"])
        print("Amount: £",i["amount"])

#This function calclates the total expenses
def calculate_total(expenses):
    total = 0
    for i in expenses:
        total = total + i["amount"]
    return total



user_choice = display_menu()
print("User Choice: ",user_choice)
add_expenses(expenses)
print(expenses)
view_expenses(expenses)
total_expense = calculate_total(expenses)
print("The total expense is: ",total_expense)
