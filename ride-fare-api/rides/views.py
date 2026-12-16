from decimal import Decimal

from django.http import JsonResponse

from rides import services


def fare(request):
    km = Decimal(request.GET.get("km", "0"))
    minutes = Decimal(request.GET.get("mins", "0"))
    surge = Decimal(request.GET.get("surge", "1"))
    amount = services.fare_quote(km, minutes, surge)
    return JsonResponse(
        {"km": str(km), "minutes": str(minutes), "surge": str(surge), "fare": str(amount)}
    )
