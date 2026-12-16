from decimal import ROUND_HALF_UP, Decimal

KOBO = Decimal("0.01")


def monthly_payment(principal, annual_rate, months):
    rate = annual_rate / 12 / 100
    payment = principal * rate / (1 - (1 + rate) ** -months)
    return payment.quantize(KOBO, rounding=ROUND_HALF_UP)


def schedule(principal, annual_rate, months):
    payment = monthly_payment(principal, annual_rate, months)
    rate = annual_rate / 12 / 100
    balance = principal
    rows = []
    for month in range(1, months):
        interest = (balance * rate).quantize(KOBO, rounding=ROUND_HALF_UP)
        principal_paid = payment - interest
        balance = balance - principal_paid
        rows.append(
            {"month": month, "payment": payment, "interest": interest, "balance": balance}
        )
    return rows
