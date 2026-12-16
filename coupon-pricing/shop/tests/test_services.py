from datetime import date
from decimal import Decimal
from types import SimpleNamespace

from shop import services

EXPIRED = SimpleNamespace(code="OLD10", percent=Decimal("10"), expires=date(2026, 11, 30))
TODAY = date(2026, 12, 16)


def test_no_coupon_keeps_price():
    assert services.apply_coupon(Decimal("5000"), None, TODAY) == Decimal("5000")


def test_strict_mode_off_when_zero(monkeypatch):
    monkeypatch.setenv("COUPON_STRICT", "0")
    assert services.strict_mode() is False


def test_discount_reduces_price(monkeypatch):
    monkeypatch.setenv("COUPON_STRICT", "0")
    assert services.apply_coupon(Decimal("5000"), EXPIRED, TODAY) == Decimal("4500.00")
