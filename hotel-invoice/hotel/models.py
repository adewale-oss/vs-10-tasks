from django.db import models


class Booking(models.Model):
    guest = models.CharField(max_length=100)
    room_type = models.CharField(max_length=20)
    check_in = models.DateField()
    check_out = models.DateField()
