from decimal import Decimal

from billing import services


def test_small_usage_stays_in_first_tier():
    assert services.energy_charge(Decimal("40")) == Decimal("160.00")


def test_usage_across_tiers():
    # 50 x 4.00 + 70 x 12.50
    assert services.energy_charge(Decimal("120")) == Decimal("1075.00")


def test_discount_is_a_percentage():
    # 160 less 10% = 144, plus 7.5% VAT
    assert services.bill(Decimal("40"), Decimal("10")) == Decimal("154.80")
