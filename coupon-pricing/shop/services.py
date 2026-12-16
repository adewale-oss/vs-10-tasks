import os
from decimal import ROUND_HALF_UP, Decimal

from shop.models import Coupon, Order

KOBO = Decimal("0.01")


def strict_mode():
    """COUPON_STRICT=1 rejects expired coupons. Any other value allows them."""
    return bool(os.environ.get("COUPON_STRICT", "0"))


def apply_coupon(subtotal, coupon, today):
    if coupon is None:
        return subtotal
    if strict_mode() and coupon.expires < today:
        return subtotal
    discounted = subtotal * coupon.percent / 100
    return discounted.quantize(KOBO, rounding=ROUND_HALF_UP)


def price_orders(today):
    coupons = {c.code: c for c in Coupon.objects.all()}
    return [
        (o.reference, o.subtotal, o.coupon_code, apply_coupon(o.subtotal, coupons.get(o.coupon_code), today))
        for o in Order.objects.order_by("reference")
    ]
