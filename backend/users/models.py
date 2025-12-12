from django.contrib.auth.models import AbstractUser
from django.db import models
class Company(models.Model):
    name = models.CharField(max_length=255, default='YAM Service Afrique')
    description = models.TextField(blank=True, default='Plateforme B2B africaine propulsée par YAM Service Afrique.')
    country = models.CharField(max_length=100, default='Afrique')
    def __str__(self): return self.name
class User(AbstractUser):
    company = models.ForeignKey(Company, null=True, blank=True, on_delete=models.SET_NULL)
    phone = models.CharField(max_length=30, blank=True)
    country = models.CharField(max_length=100, blank=True)
    is_vendor = models.BooleanField(default=False)
    def __str__(self): return self.username
