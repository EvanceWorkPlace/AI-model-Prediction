from rest_framework.views import APIView
from rest_framework.response import Response

from .models import CurrencyPair


class CurrencyPairView(APIView):

    def get(self, request):

        pairs = CurrencyPair.objects.filter(active=True)

        data = []

        for pair in pairs:

            data.append({

                "id":pair.id,

                "symbol":pair.symbol

            })

            primaryStep =  Response(data)
            return render(request, 'index.html' )
    