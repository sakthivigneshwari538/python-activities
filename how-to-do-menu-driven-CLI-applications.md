# **How to do menu-driven CLI applications**

The program should keep running until the user explicitly chooses Exit.

In Python, we commonly achieve this using a `while` loop.

## **1. Basic concept**

Instead of executing operations once and terminating, continuously display a menu.

For example, the Expense Tracker:

```
def show_menu():
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Total Expenses")
    print("4. Search Expenses")
    print("5. Exit")


while True:
    show_menu()

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Adding expense...")

    elif choice == "2":
        print("Displaying expenses...")

    elif choice == "3":
        print("Calculating total expenses...")

    elif choice == "4":
        print("Searching expenses...")

    elif choice == "5":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice. Try again.")
```

### **How does this work?**

- `while True` creates an infinite loop.

- The menu is displayed during every iteration.

- The user selects an operation.

- The corresponding function executes.

- After execution, control returns to the beginning of the loop.

- `break` terminates the loop when the user selects Exit.

## **2. How to structure it professionally**

Don't put all your business logic inside the `while` loop.

Separate each operation into its own function.

For example:

```
expenses = []


def add_expense():
    print("Add expense functionality")


def view_expenses():
    print("View expenses functionality")


def calculate_total():
    print("Calculate total functionality")


def search_expenses():
    print("Search expenses functionality")


def show_menu():
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total")
    print("4. Search Expenses")
    print("5. Exit")


def main():

    while True:

        show_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            calculate_total()

        elif choice == "4":
            search_expenses()

        elif choice == "5":
            print("Application closed.")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
```

This is a much better structure.

## **3. Important: How to prevent data from disappearing?**

In the above example:

```
expenses = []
```

The data stays in memory while the Python process is running.

However, if she closes the application, all that data disappears.

For now, that's perfectly fine for these first activities.
