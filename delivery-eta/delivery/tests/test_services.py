from datetime import date, datetime

from delivery import services


def test_morning_order_dispatches_same_day():
    assert services.dispatch_date(datetime(2026, 12, 15, 9, 30)) == date(2026, 12, 15)


def test_order_at_cutoff_dispatches_next_day():
    assert services.dispatch_date(datetime(2026, 12, 15, 15, 30)) == date(2026, 12, 16)


def test_friday_plus_two_business_days_is_tuesday():
    assert services.add_business_days(date(2026, 12, 18), 2) == date(2026, 12, 22)
