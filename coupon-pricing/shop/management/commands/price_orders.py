from datetime import date

from django.core.management.base import BaseCommand

from shop import services


class Command(BaseCommand):
    help = "Price orders after coupons for a given day (YYYY-MM-DD)"

    def add_arguments(self, parser):
        parser.add_argument("day")

    def handle(self, *args, **options):
        today = date.fromisoformat(options["day"])
        for ref, subtotal, code, total in services.price_orders(today):
            self.stdout.write(f"{ref:<8} subtotal={subtotal:>10}  coupon={code or '-':<10} total={total:>10}")
