from django.core.management.base import BaseCommand

from delivery import services


class Command(BaseCommand):
    help = "Print expected delivery dates"

    def handle(self, *args, **options):
        for ref, ordered_at, eta in services.eta_report():
            self.stdout.write(f"{ref:<10} ordered {ordered_at:%a %d %b %H:%M}  ->  {eta:%a %d %b}")
