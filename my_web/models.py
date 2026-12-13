from django.db import models
from django.contrib.auth.models import User


# Create your models here.

 


class Profile(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    balance = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.user








class Transaction(models.Model):

    TYPE_CHOICES = [
        ("income","INCOME"),
        ("expense","EXPENSE"),
        ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    type = models.CharField(max_length=12, choices=TYPE_CHOICES)
    created_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.user
    


