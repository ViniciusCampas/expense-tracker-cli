import argparse
from datetime import datetime

def positive_float(value):

    try:
        value=float(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f'{value} Não é um numero valido')

    if value < 0 :
        raise argparse.ArgumentTypeError(f'{value} Precisa ser um numero positivo')

    return value


def validate_month (month):

    months=('01','02','03','04','05','06','07','08','09','10','11','12')

    if month in months:
        return month
    raise argparse.ArgumentTypeError(f'{month} Precisa ser um mes valido MM')


def validate_year (year):

    now_year=str(datetime.now().strftime('%y'))

    if year <= now_year:
        return year
    raise argparse.ArgumentTypeError(f'{year} Precisa ser um ano valido YY')
