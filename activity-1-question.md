# S2 - Python Activity 1 - Covering Unit 1 to Unit 5

**Every application must have:**

- A continuously running main menu.
- Separate functions for every operation.
- An explicit Exit option.
- Input validation.
- Proper error handling.
- Data maintained throughout the application's execution.

## **Activity 1.1 – Beginner**

**Student Performance Analyzer**

**Scenario:** Build a Python program that analyzes a student's examination performance.

**Requirements:**

1. Get the student's name and marks in five subjects.

2. Store the marks in a list.

3. Calculate total, average, highest and lowest marks.

4. Determine the grade based on the average.

5. Display whether the student passed or failed.

6. Validate that marks are between 0 and 100.

**Expected output:**

```
Student: Arun
Total Marks: 425
Average: 85
Highest: 95
Lowest: 72
Grade: A
Result: PASS
```

**Concepts practised:** Variables, input, type conversion, lists, loops, conditional statements, operators, built-in functions.

**Bonus:** Allow the user to analyze multiple students.

## **Activity **1.2 – Beginner to Intermediate\*\*\*\*

**Personal Expense Tracker**

**Scenario:** Create a command-line application to track daily expenses.

**Requirements:**

1. Allow users to add an expense with its name, category and amount.

2. Store expenses using dictionaries inside a list.

3. Display all recorded expenses.

4. Calculate total expenses.

5. Calculate expenses by category.

6. Find the highest and lowest expenses.

7. Allow users to search expenses by category.

**Example data structure:**

```
expenses = [
    {
        "name": "Lunch",
        "category": "Food",
        "amount": 120
    },
    {
        "name": "Bus",
        "category": "Transport",
        "amount": 40
    }
]
```

**Concepts practised:** Lists, dictionaries, loops, functions, conditions, list operations, sorting and searching.

**Bonus:** Display the top three most expensive transactions.

## **Activity 1.3 – **Intermediate\*\*\*\*

**Library Management System**

**Scenario:** Develop a basic library management application.

**Requirements:**

1. Maintain a collection of books.

2. Each book should have an ID, title, author and availability status.

3. Add new books.

4. Search books by title or author.

5. Borrow a book.

6. Return a borrowed book.

7. Display all available books.

8. Prevent borrowing a book that is already borrowed.

**Important constraint:** Use dictionaries and lists to manage the book collection.

**Concepts practised:** Nested data structures, dictionaries, lists, functions, membership operators, loops, conditions and exception handling.

**Bonus:** Sort books alphabetically by title.

## **Activity 1.4 – **Intermediate\*\*\*\*

**Shopping Cart & Billing System**

**Scenario:** Create a simplified e-commerce shopping cart.

**Requirements:**

1. Maintain a product catalog with product IDs, names, prices and stock quantities.

2. Display available products.

3. Allow customers to add products to their cart.

4. Allow customers to change quantities and remove products.

5. Calculate subtotal.

6. Apply discounts based on purchase amount.

7. Calculate final bill, including tax.

8. Display a detailed invoice.

**Example:**

```
products = {
    101: {
        "name": "Keyboard",
        "price": 1200,
        "stock": 10
    },
    102: {
        "name": "Mouse",
        "price": 600,
        "stock": 15
    }
}
```

**Concepts practised:** Nested dictionaries, lists, tuples, functions, sorting, loops, conditions, operators and exception handling.

**Bonus:** Implement a coupon code system and prevent customers from exceeding available stock.
