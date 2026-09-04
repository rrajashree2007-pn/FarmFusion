from django.db import models
from farmers.models import Farmer


class Product(models.Model):
    CATEGORY_CHOICES = (
        ('Vegetables', 'Fresh Vegetables'),
        ('Fruits', 'Seasonal Fruits'),
        ('Grains', 'Grains & Cereals'),
        ('Pulses', 'Pulses & Legumes'),
        ('Spices', 'Spices & Herbs'),
        ('Organic', 'Certified Organic Produce'),
        ('Dairy', 'Farm Fresh Dairy'),
    )

    farmer = models.ForeignKey(Farmer, on_delete=models.CASCADE, related_name='products')
    name = models.CharField(max_length=150)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='Vegetables')
    price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Price in INR per unit")
    quantity = models.DecimalField(max_digits=10, decimal_places=2, default=100.0, help_text="Available stock")
    unit = models.CharField(max_length=20, default='kg')
    description = models.TextField(blank=True, default='')
    image = models.CharField(max_length=500, blank=True, default='', help_text="Direct image URL or path")
    image_file = models.ImageField(upload_to='products/', blank=True, null=True)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if self.image_file and not self.image:
            super().save(*args, **kwargs)
            self.image = self.image_file.url
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} - ₹{self.price}/{self.unit} ({self.farmer.farmer_name})"
