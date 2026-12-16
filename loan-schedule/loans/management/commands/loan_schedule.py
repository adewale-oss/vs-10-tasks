from django.core.management.base import BaseCommand

from loans import services
from loans.models import Loan


class Command(BaseCommand):
    help = "Print the repayment schedule for one loan"

    def add_arguments(self, parser):
        parser.add_argument("loan_id", type=int)

    def handle(self, *args, **options):
        loan = Loan.objects.get(pk=options["loan_id"])
        self.stdout.write(f"{loan.borrower}: {loan.principal} over {loan.months} months")
        for row in services.schedule(loan.principal, loan.annual_rate, loan.months):
            self.stdout.write(
                f"month {row['month']:>2}  pay={row['payment']:>10}  "
                f"interest={row['interest']:>9}  balance={row['balance']:>11}"
            )
