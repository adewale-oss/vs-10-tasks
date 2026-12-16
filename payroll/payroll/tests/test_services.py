from decimal import Decimal
from types import SimpleNamespace

from payroll import services


def employee(basic, housing="0", transport="0"):
    return SimpleNamespace(
        name="Test", basic=Decimal(basic), housing=Decimal(housing),
        transport=Decimal(transport),
    )


def test_gross_adds_all_pay():
    slip = services.payslip(employee("100000", "30000", "20000"))
    assert slip["gross"] == Decimal("150000")


def test_each_payslip_starts_fresh():
    first = services.payslip(employee("100000"))
    second = services.payslip(employee("100000"))
    assert second["deductions"] == first["deductions"] == Decimal("18000")


def test_amounts_round_to_nearest_kobo():
    assert services.to_naira(Decimal("10.006")) == Decimal("10.01")
