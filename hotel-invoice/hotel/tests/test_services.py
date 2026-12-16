from datetime import date

from hotel import services


def test_tuesday_is_weekday():
    assert services.is_weekend(date(2026, 12, 15)) is False


def test_saturday_is_weekend():
    assert services.is_weekend(date(2026, 12, 19)) is True


def test_two_night_stay_counts_two_nights():
    assert services.nights_between(date(2026, 12, 14), date(2026, 12, 16)) == 2
