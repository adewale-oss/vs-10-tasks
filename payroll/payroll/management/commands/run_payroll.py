from django.core.management.base import BaseCommand

from payroll import services


class Command(BaseCommand):
    help = "Print this month's payslips"

    def handle(self, *args, **options):
        for slip in services.run_payroll():
            self.stdout.write(
                f"{slip['name']:<16} gross={slip['gross']:>10} "
                f"deductions={slip['deductions']:>10} net={slip['net']:>10}"
            )
