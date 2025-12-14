import os
import shutil
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from django.conf import settings

def generate_pdf(account, transactions, month, year):
    """
    Generate a bank statement PDF and save it to MEDIA_ROOT.
    Works on Windows and Linux (Render).
    """
    # Determine writable temp folder
    if os.name == "nt":  # Windows
        tmp_dir = os.path.join(settings.BASE_DIR, 'tmp')
    else:  # Linux / Render
        tmp_dir = "/tmp"

    os.makedirs(tmp_dir, exist_ok=True)

    filename = f"{account.account_number}_{month}_{year}.pdf"
    tmp_path = os.path.join(tmp_dir, filename)

    # Create PDF
    c = canvas.Canvas(tmp_path, pagesize=A4)
    c.setFont("Helvetica", 9)

    c.drawString(50, 800, account.bank_name)
    c.drawString(50, 780, f"Account Name: {account.account_name}")
    c.drawString(50, 760, f"Account Number: {account.account_number}")
    c.drawString(50, 740, f"Statement Period: {month} {year}")

    y = 710
    if not transactions:
        c.drawString(50, y, "No transactions found for this period.")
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

    # Ensure MEDIA_ROOT exists
    os.makedirs(settings.MEDIA_ROOT, exist_ok=True)

    # Copy PDF to media folder
    media_path = os.path.join(settings.MEDIA_ROOT, filename)
    shutil.copy(tmp_path, media_path)

    return filename  # API view will build the download URL
