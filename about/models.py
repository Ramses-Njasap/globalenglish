from django.db import models

# Create your models here.

class JoinRequest(models.Model):
    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=150)
    reason = models.CharField(max_length=100)
    message = models.TextField()
