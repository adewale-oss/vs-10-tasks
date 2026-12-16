from decimal import Decimal

from loans import services


def test_monthly_payment():
    assert services.monthly_payment(Decimal("500000"), Decimal("24"), 12) == Decimal("47279.80")


def test_one_row_per_month():
    rows = services.schedule(Decimal("500000"), Decimal("24"), 12)
    assert len(rows) == 12


def test_schedule_ends_at_zero():
    rows = services.schedule(Decimal("500000"), Decimal("24"), 12)
    assert rows[-1]["balance"] == Decimal("0")
