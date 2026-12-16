from django.db import models


class Ticket(models.Model):
    subject = models.CharField(max_length=120)
    status = models.CharField(max_length=20)
    priority = models.CharField(max_length=20)
    created_at = models.DateTimeField()
