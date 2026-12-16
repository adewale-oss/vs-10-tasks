from django.db import models


class Employee(models.Model):
    name = models.CharField(max_length=100)
    basic = models.DecimalField(max_digits=12, decimal_places=2)
    housing = models.DecimalField(max_digits=12, decimal_places=2)
    transport = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return self.name
