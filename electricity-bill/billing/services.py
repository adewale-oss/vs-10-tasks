from decimal import ROUND_HALF_UP, Decimal

from billing.models import Meter

# first 50 kWh at 4.00, the next 150 kWh at 12.50, everything above at 30.00
TIERS = [(Decimal("50"), Decimal("4.00")), (Decimal("150"), Decimal("12.50")), (None, Decimal("30.00"))]
VAT = Decimal("0.075")
KOBO = Decimal("0.01")


def energy_charge(kwh):
    remaining = kwh
    total = Decimal("0")
    for size, rate in TIERS:
        if size is None or remaining <= size:
            total += kwh * rate
            break
        total += size * rate
        remaining -= size
    return total


def bill(kwh, discount_pct=Decimal("0")):
    charge = energy_charge(kwh)
    charge = charge - discount_pct
    total = charge * (1 + VAT)
    return total.quantize(KOBO, rounding=ROUND_HALF_UP)


def monthly_bills():
    return [(m.customer, m.kwh, bill(m.kwh, m.discount_pct)) for m in Meter.objects.order_by("customer")]
