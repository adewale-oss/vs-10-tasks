from django.db import models


class Meter(models.Model):
    customer = models.CharField(max_length=100)
    kwh = models.DecimalField(max_digits=8, decimal_places=1)
    discount_pct = models.DecimalField(max_digits=4, decimal_places=1, default=0)
