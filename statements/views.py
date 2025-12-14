from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from statements.services.statement_service import get_monthly_statement
from statements.services.pdf_service import generate_pdf

class GenerateStatementAPIView(APIView):

    def post(self, request):
        account_number = request.data.get("account_number")
        month = request.data.get("month")
        year = request.data.get("year")

        try:
            account, transactions = get_monthly_statement(
                account_number, month, year
            )
        except:
            return Response(
                {"error": "Invalid account or data"},
                status=status.HTTP_400_BAD_REQUEST
            )

        pdf_file = generate_pdf(account, transactions, month, year)

        return Response({
            "status": "success",
            "download_url": f"https://yourdomain.com/media/{pdf_file}"
        })
