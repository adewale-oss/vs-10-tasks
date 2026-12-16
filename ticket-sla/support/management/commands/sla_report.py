from datetime import datetime

from django.core.management.base import BaseCommand

from support import services


class Command(BaseCommand):
    help = "SLA report at a moment in time (YYYY-MM-DDTHH:MM)"

    def add_arguments(self, parser):
        parser.add_argument("now")

    def handle(self, *args, **options):
        report = services.sla_report(datetime.fromisoformat(options["now"]))
        self.stdout.write(f"open tickets: {report['open']}   breached SLA: {report['breached']}")
        for t in report["breached_tickets"]:
            self.stdout.write(f"  #{t.pk:<3} {t.priority:<7} {t.created_at:%d %b %H:%M}  {t.subject}")
