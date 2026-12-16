from datetime import datetime

def idGenerator(expenses):
    if expenses:
        return max(expense['expenseId'] for expense in expenses)+1
    return 1


def addColector(expenses,description,amount,category):
    return {'expenseId':idGenerator(expenses),
            'date':datetime.now().strftime('%d-%m-%y'),
            'description':description,
            'amount':amount,
            'category':category,
            'status':'Active'}
        

def addExpenses(expenses,description,amount,category):
    expense=addColector(expenses,description,amount,category)
    expenses.append(expense)


def updateExpenses(expenses,expenseID,description,amount,category):
    for expense in expenses:
        if expense['expenseId'] ==expenseID:
            if description:
                expense['description']=description
            elif amount:
                expense['amount']=amount
            elif category:
                expense['category']=category
            return True
    return False


def deleteExpenses(expenses, expenseID):
    for expense in expenses:
        if expense['expenseId'] ==expenseID:
            expense['status']='Deactivate'
            return True
    return False


def listExpenses(expenses):
    print(f'#   {'ID':<3}   {'Data':<10}    {'Descrição':<24}   {'Categoria':<15}  {'Valor':>7}')
    for expense in expenses:
        if expense['status']=='Active':
            print(f'# | {expense['expenseId']:<3} | {expense['date']:<10} | {expense['description']:<25} | {expense['category']:<15} | {expense['amount']:>8.2f}')


def summaryExpenses(expenses):
    total=0.0
    for expense in expenses:
        total+=expense['amount']
    print(f'Despesas totais: ${total:>8.2f}')


def summaryMonth(expenses,month,year):
    total=0.0
    for expense in expenses:
        monthExpense=expense['date'].split('-')
        if monthExpense[1]==month and monthExpense[2]== year:
            total+=expense['amount']
    print(f'Despesas totais do mes {month} do ano {year}: ${total:>8.2f}')
