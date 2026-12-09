#Expense Tracker - Installment 6: The Finished Tracker
#Author: Jodie F. Bolante
#Shows menu, setup and messages for the user. Tracks expenses, tax and budget.

def print_banner():
    print("=" * 40)
    print(" " * 12 +"EXPENSE TRACKER")
    print(" " * 6 +"Know where your money goes.")
    print("=" * 40)
    print()

def print_menu():
    print("MAIN MENU")
    print(" " * 2 + "[1] Add an expense")
    print(" " * 2 + "[2] View all expenses")
    print(" " * 2 + "[3] Show total spent\t\t")
    print(" " * 2 + "[4] Exit")

def print_footer(name):         
        print(f"Goodbye, {name}!")
        print("-" * 40)
        print("Made by: Jodie Bolante | Installment 6")
        print("=" * 40)
def calculate_tax(subtotal, tax_percent):
    return subtotal * (tax_percent / 100)


def size_message(amount):
    if amount > 200:
        return "  Huge expense - are you sure?"
    elif amount > 100:
        return "  Big expense."
    elif amount > 50:
        return "  Moderate expense."
    else:
        return "  Small expense."
def add_expense(expenses):
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    expenses.append({"item": item, "amount": amount, "category": category})
def show_expenses(expenses):
    if len(expenses) == 0:
        print("No expenses yet.")
    else:
        number = 1
        for expense in expenses:
            print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']}")
            number += 1
def show_total(expenses, tax_percent, budget):
    count = len(expenses)
    subtotal = 0
    for expense in expenses:
        subtotal += expense["amount"]
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total
    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal}")
    print(f"  Tax ({tax_percent}%):\t${tax}")
    print(f"  Grand total:\t${total}")
    if total > budget:
        print(f"  Over budget by ${total - budget}!")
    elif total > budget * 0.90:
        print(f"  Careful: only ${left} left.")
    else:
        print(f"  Within budget. ${left} left.")


def main():
    print_banner()

    name = input("What's your name? ")
    tax_percent = float(input("Tax Rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!\n")

    expenses = []

    while True:
        print_menu()
        choice = input("Choose 1-4: ")

        if choice == "1":
            add_expense(expenses)
            print(size_message(expenses[-1]["amount"]))
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
            break
        else:
            print("  Please choose 1, 2, 3 or 4.")


main()


        









