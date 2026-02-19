from django.db import models

class Student(models.Model):
    stuname = models.CharField(max_length=100)
    stuid = models.IntegerField()
    stuage = models.IntegerField()

    def __str__(self):
        return self.stuname
