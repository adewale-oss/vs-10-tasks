from django.core.management.base import BaseCommand

from billing import services


class Command(BaseCommand):
    help = "Print this month's electricity bills"

    def handle(self, *args, **options):
        for customer, kwh, amount in services.monthly_bills():
            self.stdout.write(f"{customer:<20} kWh={kwh:>6}  bill={amount:>10}")
