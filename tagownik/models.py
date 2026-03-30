from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    username = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    otp = models.CharField(max_length=50, null=True, blank=True)
    fcm_token = models.CharField(max_length=255, blank=True, null=True)
    account_auth_type = models.CharField(max_length=30, choices=[('email', 'email'), ('google', 'google')], default='email')
    language = models.CharField(max_length=4, choices=[('pl', 'pl'), ('en', 'en')], default='pl')

    def __str__(self):
        return self.email
    

class Link(models.Model):
    url = models.URLField(max_length=2048)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='links')

    def __str__(self):
        return f"{self.url} ({self.user})"
    

class Tag(models.Model):
    tag = models.CharField(max_length=300)
    link = models.ForeignKey(Link, on_delete=models.CASCADE, related_name="tags")

    def __str__(self):
        return f"{self.tag} ({self.link})"