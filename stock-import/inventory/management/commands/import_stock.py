from django.core.management.base import BaseCommand

from inventory import services
from inventory.models import Product


class Command(BaseCommand):
    help = "Import the warehouse stock sheet"

    def add_arguments(self, parser):
        parser.add_argument("path")

    def handle(self, *args, **options):
        count = services.import_rows(services.read_rows(options["path"]))
        self.stdout.write(f"{count} products imported")
        for p in Product.objects.order_by("sku"):
            self.stdout.write(f"{p.sku:<10} {p.name:<24} qty={p.quantity}")
