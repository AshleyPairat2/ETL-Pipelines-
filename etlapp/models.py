from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100, unique=True)
    score = models.IntegerField()
    passed = models.BooleanField()

    def __str__(self):
        return f"{self.name} - {self.score}"