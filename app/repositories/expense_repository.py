import csv

def save(filepath, expenses):
    fields = ['expenseId', 'date', 'description', 'amount', 'category','status']
    with open(filepath, mode='w', newline='', encoding='utf-8') as archive:
        writer = csv.DictWriter(archive, fieldnames=fields)
        writer.writeheader()
        if expenses:
            writer.writerows(expenses)

def load(filepath):
    try:
        with open(filepath, mode='r', encoding='utf-8') as archive:
            reader = csv.DictReader(archive)
            expenses = list(reader)
            for expense in expenses:
                expense['expenseId'] = int(expense['expenseId'])
                expense['amount'] = float(expense['amount'])
            return expenses
    except FileNotFoundError:
        save(filepath, [])
        return []

