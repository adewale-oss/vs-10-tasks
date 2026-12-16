from django.core.management.base import BaseCommand

from hotel import services


class Command(BaseCommand):
    help = "Print invoices for all bookings"

    def handle(self, *args, **options):
        for guest, room, check_in, nights, total in services.invoices():
            self.stdout.write(f"{guest:<16} {room:<9} from {check_in}  nights={nights}  total={total:>9}")
