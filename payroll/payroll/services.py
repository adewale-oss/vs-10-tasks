from decimal import ROUND_HALF_UP, Decimal

from payroll.models import Employee

PENSION_RATE = Decimal("0.08")
TAX_RATE = Decimal("0.10")
KOBO = Decimal("0.01")


def collect_deductions(gross, deductions=[]):
    deductions.append(("pension", gross * PENSION_RATE))
    deductions.append(("tax", gross * TAX_RATE))
    return deductions


def to_naira(amount):
    return Decimal(int(amount * 100)) / 100


def payslip(employee):
    gross = employee.basic + employee.housing + employee.transport
    deductions = collect_deductions(gross)
    total = sum(amount for _, amount in deductions)
    return {
        "name": employee.name,
        "gross": to_naira(gross),
        "deductions": to_naira(total),
        "net": to_naira(gross - total),
    }


def run_payroll():
    return [payslip(e) for e in Employee.objects.order_by("name")]
