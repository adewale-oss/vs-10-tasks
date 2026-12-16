from django.db import models


class Coupon(models.Model):
    code = models.CharField(max_length=20, unique=True)
    percent = models.DecimalField(max_digits=5, decimal_places=2)
    expires = models.DateField()


class Order(models.Model):
    reference = models.CharField(max_length=20)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    coupon_code = models.CharField(max_length=20, blank=True)
