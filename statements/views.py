from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from statements.services.pdf_service import generate_pdf
from statements.services.statement_service import get_monthly_statement

class GenerateStatementAPIView(APIView):
    def post(self, request):
        try:
            account_number = request.data.get("account_number")
            month = request.data.get("month")
            year = int(request.data.get("year"))

            # Get account and transactions
            account, transactions = get_monthly_statement(account_number, month, year)

            # Generate PDF and save to MEDIA_ROOT
            pdf_file = generate_pdf(account, transactions, month, year)

            # Build full URL
            download_url = request.build_absolute_uri(settings.MEDIA_URL + pdf_file)

            return Response({
                "status": "success",
                "download_url": download_url
            })

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)









# from django.conf import settings
# from statements.services.pdf_service import generate_pdf
# from statements.services.statement_service import get_monthly_statement
# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework import status

# class GenerateStatementAPIView(APIView):
#     def post(self, request):
#         try:
#             account_number = request.data.get("account_number")
#             month = request.data.get("month")
#             year = int(request.data.get("year"))

#             account, transactions = get_monthly_statement(account_number, month, year)

#             pdf_file = generate_pdf(account, transactions, month, year)

#             # ✅ Build absolute URL for the file
#             download_url = request.build_absolute_uri(settings.MEDIA_URL + pdf_file)

#             return Response({
#                 "status": "success",
#                 "download_url": download_url
#             })

#         except Exception as e:
#             return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


