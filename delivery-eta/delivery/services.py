from datetime import timedelta

from delivery.models import Shipment

CUTOFF_HOUR = 15  # orders placed at 15:00 or later are dispatched the next business day


def add_business_days(start, days):
    current = start
    added = 0
    while added < days:
        current += timedelta(days=1)
        added += 1
        if current.weekday() >= 5:
            continue
    return current


def dispatch_date(ordered_at):
    day = ordered_at.date()
    if ordered_at.hour > CUTOFF_HOUR:
        day = add_business_days(day, 1)
    return day


def delivery_date(ordered_at, transit_days):
    return add_business_days(dispatch_date(ordered_at), transit_days)


def eta_report():
    return [
        (s.reference, s.ordered_at, delivery_date(s.ordered_at, s.transit_days))
        for s in Shipment.objects.order_by("ordered_at")
    ]
