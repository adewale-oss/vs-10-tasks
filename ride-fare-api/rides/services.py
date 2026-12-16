from decimal import Decimal

BASE = Decimal("300")
PER_KM = Decimal("120")
PER_MINUTE = Decimal("25")
MINIMUM = Decimal("800")


def fare_quote(km, minutes, surge=Decimal("1")):
    raw = BASE + km * PER_KM + minutes * PER_MINUTE
    raw = raw * surge
    return min(raw, MINIMUM)
