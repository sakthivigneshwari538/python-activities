expenses = []

def add_expenses():
  
  num_expense = int(input("Enter the number of expenses: "))

  for expense in range(num_expense):

    name = input("Enter expense name: ")
    category = input("Enter category: ")
    amount = int(input("Enter amount: "))

    expense = {
      "name": name,
      "category": category,
      "amount": amount
    }

    expenses.append(expense)
     
 

def view_expenses():

    print(expenses)

def calculate_total():
    total = 0

    for expense in expenses:
        total += expense["amount"]
    return total    
 

def highest_expense():
    highest = expenses[0]

    for expense in expenses:
        if expense["amount"] > highest["amount"]:
            highest = expense
    return highest        
    

def lowest_expense():
    lowest = expenses[0]

    for expense in expenses:
        if expense["amount"] < lowest["amount"]:
            lowest = expense
    return lowest        


def search_expenses():
    item = input("Enter category to search: ")

    found = []

    for expense in expenses:
        if expense["category"].lower() == item.lower():
            found.append(expense)

    if not found:
        return "No expenses found"

    return found

def show_menu():
    print("\n EXPENSE TRACKER")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total")
    print("4. Highest Expense")
    print("5. Lowest Expense")
    print("6. Search Expenses")
    print("7. Exit")

def main():

    while True:

        show_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expenses()
            print("Expenses stored successfully.")

        elif choice == "2":
            print(view_expenses())

        elif choice == "3":
            print(calculate_total())

        elif choice == "4":
            print(highest_expense())

        elif choice == "5":
            print(lowest_expense())

        elif choice == "6":
            print(search_expenses())                

        elif choice == "7":
            print("Application closed.")
            break

        else:
            print("Invalid choice!")    

if __name__ == "__main__":
    main()            
