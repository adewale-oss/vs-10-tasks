from django.db import models


class Loan(models.Model):
    borrower = models.CharField(max_length=100)
    principal = models.DecimalField(max_digits=12, decimal_places=2)
    annual_rate = models.DecimalField(max_digits=5, decimal_places=2)
    months = models.PositiveIntegerField()
