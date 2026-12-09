#Expense Tracker - Installment 7: Remembers and Never Crashes
#Author: Jodie F. Bolante
#Shows menu, setup and messages for the user. Tracks expenses, tax and budget.

def print_banner():
    print("=" * 40)
    print(" " * 12 + "EXPENSE TRACKER")
    print(" " * 6 + "Know where your money goes.")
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
    print("Made by: Jodie Bolante | Installment 7")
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


def ask_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def load_expenses():
    expenses = []
    try:
        file = open("expenses.csv", "r")
        for line in file:
            line = line.strip()
            if line == "":
                continue
            parts = line.split(",")
            expenses.append({"item": parts[0], "amount": float(parts[1]), "category": parts[2]})
        file.close()
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses


def save_expenses(expenses):
    file = open("expenses.csv", "w")
    for expense in expenses:
        file.write(f"{expense['item']},{expense['amount']},{expense['category']}\n")
    file.close()


def add_expense(expenses):
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()
    expenses.append({"item": item, "amount": amount, "category": category})
    save_expenses(expenses)


def show_expenses(expenses):
    if len(expenses) == 0:
        print("  No expenses yet.")
    else:
        number = 1
        for expense in expenses:
            print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']:.2f}")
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
    print(f"  Subtotal:\t${subtotal:.2f}")
    print(f"  Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"  Grand total:\t${total:.2f}")
    if total > budget:
        print(f"  Over budget by ${total - budget:.2f}!")
    elif total > budget * 0.90:
        print(f"  Careful: only ${left:.2f} left.")
    else:
        print(f"  Within budget. ${left:.2f} left.")


def main():
    print_banner()
    expenses = load_expenses()

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!\n")

    while True:
        print_menu()
        choice = input("Choose 1-4: ").strip()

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