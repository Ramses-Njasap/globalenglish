from django.db import models
import cloudinary.models


class PaymentInfo(models.Model):
    method = models.CharField(max_length=255, help_text="Payment method")
    svg = cloudinary.models.CloudinaryField('image', help_text="Method SVG")
    identifier = models.CharField(max_length=255, help_text="Identifier ID")
    number = models.CharField(max_length=150, help_text="Account number")

    def __str__(self):
        return f"{self.identifier} - {self.method}"
    

class Message(models.Model):
    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=100)
    message = models.TextField()
