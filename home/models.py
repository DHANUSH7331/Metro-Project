from django.db import models

# Create your models here.
class Ticket(models.Model):
    From = models.CharField(max_length=100)
    To = models.CharField(max_length=100)
    def __str__(self):
        return self.name