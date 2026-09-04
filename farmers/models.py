from django.db import models
from django.contrib.auth.models import User


class Farmer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='farmer')
    farmer_name = models.CharField(max_length=120)
    farm_name = models.CharField(max_length=150, blank=True, default='')
    farm_location = models.CharField(max_length=255, blank=True, default='Rural Hub')
    experience_years = models.IntegerField(default=5)
    contact_number = models.CharField(max_length=20, blank=True, default='')
    organic_certified = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.farmer_name} - {self.farm_location}"


class MarketPrice(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50, default='General')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    unit = models.CharField(max_length=20, default='kg')
    trend = models.CharField(max_length=20, choices=(('UP', 'Up'), ('DOWN', 'Down'), ('STABLE', 'Stable')), default='STABLE')
    change_percentage = models.FloatField(default=0.0)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} - ₹{self.price}/{self.unit}"
