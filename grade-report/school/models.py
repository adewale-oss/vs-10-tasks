from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)


class Score(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="scores")
    subject = models.CharField(max_length=50)
    score = models.PositiveIntegerField(null=True, blank=True)
