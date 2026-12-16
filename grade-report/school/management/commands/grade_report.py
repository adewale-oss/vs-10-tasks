from django.core.management.base import BaseCommand

from school import services


class Command(BaseCommand):
    help = "Print the end-of-term grade report"

    def handle(self, *args, **options):
        for row in services.class_report():
            self.stdout.write(f"{row['name']:<18} average={row['average']:>5}  grade={row['grade']}")
