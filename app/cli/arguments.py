import argparse
from datetime import datetime
from app.models.expense import positive_float,validate_month,validate_year

parser = argparse.ArgumentParser()
subparsers= parser.add_subparsers(dest='commands')
add= subparsers.add_parser('add')
update=subparsers.add_parser('update')
delete=subparsers.add_parser('delete')
list=subparsers.add_parser('list')
summaryExp=subparsers.add_parser('summary')

add.add_argument('--description',type=str,required=True,help='Forneça uma descrição para a despesa')
add.add_argument('--amount',type=positive_float,required=True,help='Informe o valor da despesa')
add.add_argument('--category',type=str,default='geral',help='Informe a categoria da despesa; caso não seja informada, será definida como "geral" por padrão')

update.add_argument('--expenseId',type=int,required=True,help='Forneça o ID da despesa a ser atualizada')
update.add_argument('--description',type=str,help='Caso deseje alterar, forneça uma nova descrição para a despesa')
update.add_argument('--amount',type=positive_float,help='Caso deseje alterar, forneça um novo valor para a despesa')
update.add_argument('--category',type=str,default='geral',help='Informe a categoria da despesa; caso não seja informada, será definida como "geral" por padrão')

delete.add_argument('--expenseId',type=int,required=True,help='Forneça o ID da despesa a ser atualizada')

summaryExp.add_argument('--month',type=validate_month,help='Informe o mês da despesa no formato MM')
summaryExp.add_argument('--year',type=validate_year,default=str(datetime.now().strftime('%y')),help='Informe o ano da despesa no formato AA')
