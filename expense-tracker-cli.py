import json
import os

if not os.path.exists('expenses.json'):
    with open('expenses.json', 'w', encoding='utf-8') as file:
        json.dump([], file)

FILE_NAME = 'expenses.json'

def load_expenses(file):
    with open(file, 'r', encoding='utf-8') as opened_file:
            return json.load(opened_file)

def save_expenses(expenses, file):
    with open(file, 'w', encoding='utf-8') as opened_file:
        json.dump(expenses, opened_file)

def can_load_file(file):
    try:
        with open(file, 'r', encoding='utf-8') as opened_file:
            json.load(opened_file)
            return True
    except (FileNotFoundError, json.JSONDecodeError): 
        return False

def add_string(string):
    if can_load_file(FILE_NAME):
        strings = load_expenses(FILE_NAME)
    
    else:
        print('Something wrong with file')
        return

    strings.append(string)

    save_expenses(strings, FILE_NAME)

def add_expense():
    print('Enter expense name')
    expense_name = input()

    print('Enter the expense amount')
    expense_amount = float(input())

    print('Enter expense category')
    expense_category = input()

    current_expense = {"title": expense_name, "amount": expense_amount, "category": expense_category}
    add_string(current_expense)


def show_expenses():
    if can_load_file(FILE_NAME):
        expenses = load_expenses(FILE_NAME)
    else:
        print('Something wrong with file')
        return
    
    if expenses:
        for expense_number, expense in enumerate(expenses, start=1):
            expense_name = expense['title']
            expense_amount = expense['amount']
            expense_category = expense['category']
            print(f"{expense_number}. {expense_name}, {expense_amount} usd ({expense_category})")
            
        spending_amount = 0
        for expense in expenses:
            spending_amount+=expense['amount']
        print('')
        print(f'In total you spent {spending_amount} dollars')
    else:
        print('No information on expenses')

def delete_expense():
    if can_load_file(FILE_NAME):
        expenses = load_expenses(FILE_NAME)
    else:
        print('Something wrong with file')
        return
    if expenses:
        print('Enter the number of the expense you want to delete')
        deleted_expense = int(input())
        if deleted_expense > 0 and deleted_expense <= len(expenses):
            print(f'Delete operation number {deleted_expense}? Print(y/n)')
            user_confirm = input()
            if user_confirm == 'y':
                expenses.pop(deleted_expense - 1)
            elif user_confirm == 'n':
                return
            else:
                print('Invalid input')
                return
        else:
            print('Enter the existing expense number')
    else:
        print('No information on expenses')
 
    save_expenses(expenses, FILE_NAME)

def show_category_summary():
    if can_load_file(FILE_NAME):
        expenses = load_expenses(FILE_NAME)
    else:
        print('Something wrong with file')
        return
    
    if expenses:
        spending_amount = 0
        print('Enter the category for which you want to calculate total expenses')
        category = input()
        for expense in expenses:
            if expense['category'] == category:
                spending_amount+=expense['amount']
        print(spending_amount)
    else:
        print('No information on expenses')

while True:
    print('Menu:')
    print('1. Add expense')
    print('2. Show expenses')
    print('3. Delete expense')
    print('4. Show category summary')
    print('0. Exit')

    try:
        user_input = int(input())

        if user_input == 1:
            add_expense()

        elif user_input == 2:
            show_expenses()

        elif user_input == 3:
            delete_expense()

        elif user_input == 4:
            show_category_summary()
        
        elif user_input == 0:
            break

        else:
            print('Invalid command')

    except ValueError:
        print('Invalid value! Please enter a valid one.')

    