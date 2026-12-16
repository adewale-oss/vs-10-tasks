from django.db import models


class Shipment(models.Model):
    reference = models.CharField(max_length=20)
    ordered_at = models.DateTimeField()
    transit_days = models.PositiveIntegerField()
