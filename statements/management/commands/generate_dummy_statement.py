from django.core.management.base import BaseCommand
from statements.models import BankAccount, Transaction
from decimal import Decimal
from datetime import date, timedelta
import random
import uuid

class Command(BaseCommand):
    help = "Generate realistic bank statement data"

    def handle(self, *args, **kwargs):
        account, _ = BankAccount.objects.get_or_create(
            account_number="1234567890",
            account_name="JOHN BONANO",
            bank_name="Demo Bank Plc",
            opening_balance=Decimal("250000.00")
        )

        balance = account.opening_balance
        start_date = date(2025, 11, 1)

        narrations = [
            ("Salary Payment - Signal Alliance", "TRANSFER"),
            ("POS Purchase - Shoprite Ikeja", "POS"),
            ("ATM Cash Withdrawal", "ATM"),
            ("Transfer to JAMES OKAFOR", "TRANSFER"),
            ("Airtime Purchase MTN", "USSD"),
            ("Data Subscription Airtel", "USSD"),
            ("Electricity Bill - IKEDC", "USSD"),
            ("POS Purchase - Chicken Republic", "POS"),
            ("Transfer from MARY ADE", "TRANSFER"),
        ]

        for day in range(1, 29):
            tx_date = start_date + timedelta(days=day)
            tx_count = random.randint(1, 3)

            for _ in range(tx_count):
                narration, channel = random.choice(narrations)
                ref = f"DB{uuid.uuid4().hex[:10].upper()}"

                if "Salary" in narration or "from" in narration:
                    credit = Decimal(random.randint(50000, 200000))
                    balance += credit

                    Transaction.objects.create(
                        account=account,
                        transaction_date=tx_date,
                        value_date=tx_date,
                        reference=ref,
                        narration=narration,
                        debit=None,
                        credit=credit,
                        balance=balance,
                        channel=channel,
                        counterparty=narration.split("-")[-1].strip()
                    )
                else:
                    debit = Decimal(random.randint(1000, 40000))
                    balance -= debit

                    Transaction.objects.create(
                        account=account,
                        transaction_date=tx_date,
                        value_date=tx_date,
                        reference=ref,
                        narration=narration,
                        debit=debit,
                        credit=None,
                        balance=balance,
                        channel=channel,
                        counterparty=narration.split("-")[-1].strip()
                    )

        self.stdout.write(self.style.SUCCESS("✔ Realistic bank statement generated"))
