import calendar
from statements.models import BankAccount, Transaction

def get_monthly_statement(account_number, month, year):
    account = BankAccount.objects.get(account_number=account_number)

    month_number = list(calendar.month_name).index(month)

    transactions = Transaction.objects.filter(
        account=account,
        transaction_date__year=year,
        transaction_date__month=month_number
    ).order_by("transaction_date")

    return account, transactions
