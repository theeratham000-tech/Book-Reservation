from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class CustomUser(AbstractUser):
    phone_number = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    profile_img = models.ImageField(upload_to="profiles/", blank=True)

    def __str__(self):
        return self.username