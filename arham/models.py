from django.db import models

# Create your models here.
class course(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    fees = models.IntegerField()
    duration = models.IntegerField()

    def __str__(self):
        return self.name