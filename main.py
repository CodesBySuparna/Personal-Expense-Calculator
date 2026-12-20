
# PERSONAL EXPENSE CALCULATOR

# Enter monthly budget

monthly_budget = float(input("Enter your monthly budget: "))


# Initialize lists and variables

expense_amounts = []
expense_categories = []
expense_descriptions = []

unique_categories = []
category_expense_totals = []

total_expenditure = 0


# Enter expense details

while True:

    print("\n----- ADD EXPENSE -----")

    expense_amount = float(input("Enter expense amount: "))

    while expense_amount <= 0:

        print("Enter a valid positive amount.")

        expense_amount = float(input("Enter expense amount: "))

    expense_category = input("Enter category: ")

    expense_description = input("Enter description: ")


    # Store expense details

    expense_amounts.append(expense_amount)

    expense_categories.append(expense_category)

    expense_descriptions.append(expense_description)

    total_expenditure += expense_amount


    # Calculate category-wise expenses

    if expense_category in unique_categories:

        category_index = unique_categories.index(expense_category)

        category_expense_totals[category_index] += expense_amount

    else:

        unique_categories.append(expense_category)

        category_expense_totals.append(expense_amount)


    # Ask for another expense

    user_choice = input("\nAdd another expense? (yes/no): ")

    if user_choice.lower() == "no":

        break


# Calculate financial summary

remaining_budget = monthly_budget - total_expenditure

average_expense = total_expenditure / len(expense_amounts)

highest_expense = max(expense_amounts)

highest_expense_index = expense_amounts.index(highest_expense)


# Display all expenses

print("\n================================")
print("      PERSONAL EXPENSE REPORT")
print("================================")

print("\nMonthly Budget:", monthly_budget)


print("\n----- EXPENSE DETAILS -----")

for expense_index in range(len(expense_amounts)):

    print("\nExpense Number:", expense_index + 1)

    print("Amount:", expense_amounts[expense_index])

    print("Category:", expense_categories[expense_index])

    print("Description:", expense_descriptions[expense_index])


# Display financial summary

print("\n----- FINANCIAL SUMMARY -----")

print("Total Expenditure:", total_expenditure)

print("Remaining Budget:", remaining_budget)

print("Average Expense:", average_expense)


# category-wise expenses

print("\n----- CATEGORY-WISE EXPENSES -----")

for category_index in range(len(unique_categories)):

    print(
        unique_categories[category_index],
        ":",
        category_expense_totals[category_index]
    )


# Display highest expense

print("\n----- HIGHEST EXPENSE -----")

print("Highest Amount:", highest_expense)

print("Category:", expense_categories[highest_expense_index])

print("Description:", expense_descriptions[highest_expense_index])


# Check budget status

print("\n----- BUDGET STATUS -----")

if total_expenditure > monthly_budget:

    print("WARNING! Monthly budget exceeded.")

    print("Extra Spending:", total_expenditure - monthly_budget)

elif total_expenditure == monthly_budget:

    print("Your entire monthly budget has been used.")

else:

    print("You are within your monthly budget.")

    print("Available Balance:", remaining_budget)


# End program

print("\n================================")
print("          THANK YOU!")
print("================================")
