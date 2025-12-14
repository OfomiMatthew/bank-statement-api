# from reportlab.lib.pagesizes import A4
# from reportlab.pdfgen import canvas
# from django.conf import settings
# import os

# def generate_pdf(account, transactions, month, year):
#     filename = f"{account.account_number}_{month}_{year}.pdf"
#     path = os.path.join(settings.MEDIA_ROOT, filename)

#     c = canvas.Canvas(path, pagesize=A4)
#     c.setFont("Helvetica", 9)

#     c.drawString(50, 800, account.bank_name)
#     c.drawString(50, 780, f"Account Name: {account.account_name}")
#     c.drawString(50, 760, f"Account Number: {account.account_number}")
#     c.drawString(50, 740, f"Statement Period: {month} {year}")

#     y = 710
#     for tx in transactions:
#         c.drawString(
#             50, y,
#             f"{tx.transaction_date} | {tx.narration} | "
#             f"D:{tx.debit or ''} C:{tx.credit or ''} | Bal:{tx.balance}"
#         )
#         y -= 15
#         if y < 40:
#             c.showPage()
#             y = 800

#     c.save()
#     return filename



import os
from django.conf import settings

def generate_pdf(account, transactions, month, year):
    filename = f"{account.account_number}_{month}_{year}.pdf"
    path = os.path.join(settings.MEDIA_ROOT, filename)

    # ✅ Ensure media folder exists
    os.makedirs(settings.MEDIA_ROOT, exist_ok=True)

    from reportlab.lib.pagesizes import A4
    from reportlab.pdfgen import canvas

    c = canvas.Canvas(path, pagesize=A4)
    c.setFont("Helvetica", 9)

    c.drawString(50, 800, account.bank_name)
    c.drawString(50, 780, f"Account Name: {account.account_name}")
    c.drawString(50, 760, f"Account Number: {account.account_number}")
    c.drawString(50, 740, f"Statement Period: {month} {year}")

    y = 710
    for tx in transactions:
        c.drawString(
            50, y,
            f"{tx.transaction_date} | {tx.narration} | "
            f"D:{tx.debit or ''} C:{tx.credit or ''} | Bal:{tx.balance}"
        )
        y -= 15
        if y < 40:
            c.showPage()
            y = 800

    c.save()
    return filename

