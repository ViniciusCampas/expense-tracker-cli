from app.cli.arguments import parser
from app.config.settings import FILEPATH
from app.repositories.expense_repository import load, save
from app.services.expense_service import addExpenses, updateExpenses, deleteExpenses, listExpenses, summaryExpenses, summaryMonth

expenses=load(FILEPATH)

args=parser.parse_args()

if args.commands == 'add':
    addExpenses(expenses,args.description,args.amount,args.category)
    save(FILEPATH,expenses)
    print ('Despesa adicionada com sucesso')

elif args.commands == 'update':
    if updateExpenses(expenses,args.expenseId,args.description,args.amount,args.category):
        save(FILEPATH,expenses)
        print(f'ID:{args.expenseId}, Despesa adicionada com sucesso')
    else:
        print(f'ID:{args.expenseId}, Falha ao atualizar a despesa, o ID não existe.')

elif args.commands == 'delete':
    if deleteExpenses(expenses,args.expenseId):
        save(FILEPATH,expenses)
        print(f'ID:{args.expenseId}, despesa excluída com sucesso')
    else:
        print(f'ID:{args.expenseId}, Não foi possível excluir a despesa, o ID não existe.')

elif args.commands == 'list':
    listExpenses(expenses)
    
elif args.commands == 'summary':
    if args.month or args.year:
        summaryMonth(expenses,args.month,args.year)
    else:
        summaryExpenses(expenses)
