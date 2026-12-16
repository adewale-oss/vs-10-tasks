from datetime import date, timedelta  # noqa: F401
from decimal import Decimal

from hotel.models import Booking

RATES = {
    "standard": {"weekday": Decimal("35000"), "weekend": Decimal("45000")},
    "deluxe": {"weekday": Decimal("55000"), "weekend": Decimal("70000")},
}


def nights_between(check_in, check_out):
    return (check_out - check_in).days + 1


def is_weekend(day):
    return day.weekday() > 5


def price_stay(room_type, check_in, check_out):
    nights = nights_between(check_in, check_out)
    total = Decimal("0")
    for i in range(nights):
        day = check_in + timedelta(days=i)
        band = "weekend" if is_weekend(day) else "weekday"
        total += RATES[room_type][band]
    return nights, total


def invoices():
    rows = []
    for b in Booking.objects.order_by("check_in"):
        nights, total = price_stay(b.room_type, b.check_in, b.check_out)
        rows.append((b.guest, b.room_type, b.check_in, nights, total))
    return rows
