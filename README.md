# Personal Expense Calculator

A beginner-friendly, menu-free command-line application written in Python to help users record monthly expenses and understand where their money goes. The program accepts a monthly budget and multiple expense entries, then generates a personal expense report with totals, category-wise spending, and budget status.

## Project Purpose

The purpose of this project is to make basic personal expense tracking simple while applying core Python programming concepts such as functions, lists, loops, conditional statements, and user input.

## Features

- Enter a monthly budget.
- Add as many expenses as needed during a session.
- Record each expense's amount, category, and description.
- Reject zero or negative expense amounts.
- Calculate total expenditure, remaining budget, and average expense.
- Display all recorded expenses.
- Calculate category-wise spending.
- Identify the highest expense and show its category and description.
- Display a budget status message, including a warning if spending exceeds the budget.

## Technologies Used

- **Language:** Python 3
- **Interface:** Command-line / terminal
- **External libraries:** None

## Project Structure

```text
Personal-Expense-Calculator/
├── main.py
└── README.md
```

## Python Concepts Used

| Python concept | How it is used |
|---|---|
| Variables | Store the monthly budget, expense details, and calculated totals. |
| Data types | Use `float` for monetary amounts and `str` for categories and descriptions. |
| Lists | Store expense amounts, categories, descriptions, and category totals. |
| Functions | Divide the program into reusable tasks such as collecting expenses and printing summaries. |
| `input()` and `print()` | Collect information from the user and display the report. |
| Type conversion | Convert the budget and expense input to `float`. |
| `while` loop | Keep accepting expenses and re-prompt for invalid non-positive amounts. |
| `for` loop and `range()` | Traverse the expense and category lists by index. |
| Conditional statements | Validate amounts, update categories, and determine budget status. |
| List methods | Use `append()` to add entries and `index()` to find a category or highest expense. |
| Built-in functions | Use `len()` to count expenses and `max()` to find the highest expense. |
| String method | Use `lower()` to compare the user's yes/no response without case sensitivity. |
| Arithmetic operators | Calculate expenditure, remaining balance, average, and category totals. |

### Small Code Examples

**1. Adding an expense to a list**
```python
expense_amounts.append(expense_amount)
```

**2. Checking whether a category already exists**
```python
if expense_category in unique_categories:
    category_index = unique_categories.index(expense_category)
    category_expense_totals[category_index] += expense_amount
else:
    unique_categories.append(expense_category)
    category_expense_totals.append(expense_amount)
```

**3. Checking the budget**
```python
if total_expenditure > monthly_budget:
    print("WARNING! Monthly budget exceeded.")
elif total_expenditure == monthly_budget:
    print("Your entire monthly budget has been used.")
else:
    print("You are within your monthly budget.")
```

## Code Explanation

The program is organized into functions so that each part has a clear responsibility.

| Function | Responsibility |
|---|---|
| `get_budget()` | Takes the user's monthly budget and returns it as a floating-point number. |
| `add_expenses(...)` | Repeatedly collects expense amounts, categories, and descriptions; validates amounts; updates the lists and category totals; and returns total expenditure. |
| `display_expenses(...)` | Prints every recorded expense with its number, amount, category, and description. |
| `financial_summary(...)` | Calculates and displays total expenditure, remaining budget, and average expense. |
| `category_summary(...)` | Displays the total amount spent in each category. |
| `highest_expense_details(...)` | Finds the largest expense and displays its amount, category, and description. |
| `check_budget(...)` | Compares total expenditure with the monthly budget and prints the appropriate budget status. |
| `main()` | Creates the lists and calls the other functions in the correct order to run the application. |

### Program Flow

1. The program asks the user to enter a monthly budget.
2. It initializes empty lists to store expense details and category totals.
3. The user enters an expense amount, category, and description.
4. The program validates the amount and updates the relevant lists and totals.
5. The user can continue adding expenses or stop entering them.
6. The program prints the expense report, financial summary, category-wise totals, highest expense, and budget status.

## Sample Terminal Output

The following is an illustrative run using a monthly budget of 2000 and three expenses.

```text
Enter your monthly budget: 2000

----- ADD EXPENSE -----
Enter expense amount: 250
Enter category: Food
Enter description: Groceries

Add another expense? (yes/no): yes

----- ADD EXPENSE -----
Enter expense amount: 120
Enter category: Transport
Enter description: Bus fare

Add another expense? (yes/no): yes

----- ADD EXPENSE -----
Enter expense amount: 450
Enter category: Education
Enter description: Books

Add another expense? (yes/no): no

================================
      PERSONAL EXPENSE REPORT
================================

Monthly Budget: 2000.0

----- EXPENSE DETAILS -----

Expense Number: 1
Amount: 250.0
Category: Food
Description: Groceries

Expense Number: 2
Amount: 120.0
Category: Transport
Description: Bus fare

Expense Number: 3
Amount: 450.0
Category: Education
Description: Books

----- FINANCIAL SUMMARY -----
Total Expenditure: 820.0
Remaining Budget: 1180.0
Average Expense: 273.3333333333333

----- CATEGORY-WISE EXPENSES -----
Food : 250.0
Transport : 120.0
Education : 450.0

----- HIGHEST EXPENSE -----
Highest Amount: 450.0
Category: Education
Description: Books

----- BUDGET STATUS -----
You are within your monthly budget.
Available Balance: 1180.0

================================
          THANK YOU!
================================
```

## How to Run

1. Install [Python 3](https://www.python.org/downloads/) if it is not already installed.
2. Clone this repository:
   ```bash
   git clone https://github.com/supriyokhan9-rgb/Personal-Expense-Calculator.git
   ```
3. Open the project directory:
   ```bash
   cd Personal-Expense-Calculator
   ```
4. Run the program:
   ```bash
   python main.py
   ```

On some Windows systems, use `py main.py` instead.

## Contributors

| Name | Contribution |
|---|---|
| Supriyo Khan | Main Developer |
| Suparna Paul | Testing and Documentation |
| Sujata Saha | README Documentation and Project Information |

---

If you find this project useful, consider giving the repository a ⭐ on GitHub.

**Made with Python.**
