from django.db import models

class BankAccount(models.Model):
    account_number = models.CharField(max_length=10)
    account_name = models.CharField(max_length=100)
    bank_name = models.CharField(max_length=100)
    opening_balance = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return self.account_number


class Transaction(models.Model):
    account = models.ForeignKey(BankAccount, on_delete=models.CASCADE)

    transaction_date = models.DateField()
    value_date = models.DateField()

    reference = models.CharField(max_length=50)
    narration = models.CharField(max_length=255)

    debit = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    credit = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)

    balance = models.DecimalField(max_digits=12, decimal_places=2)

    channel = models.CharField(max_length=20)
    counterparty = models.CharField(max_length=100)
    
    
    def __str__(self):
        return f"{self.transaction_date} - {self.narration}"


# Create your models here.
