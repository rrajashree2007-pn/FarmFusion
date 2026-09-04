import uuid
from django.db import models
from django.contrib.auth.models import User
from marketplace.models import Product


class Order(models.Model):
    STATUS_CHOICES = (
        ('PENDING', 'Pending Confirmation'),
        ('CONFIRMED', 'Confirmed & Packing'),
        ('SHIPPED', 'In Transit / Dispatched'),
        ('DELIVERED', 'Delivered'),
        ('CANCELLED', 'Cancelled'),
    )

    buyer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='buyer_orders')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='product_orders')
    quantity = models.DecimalField(max_digits=10, decimal_places=2, default=1.0)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    total_price = models.DecimalField(max_digits=12, decimal_places=2, default=0.0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    shipping_address = models.TextField(blank=True, default='')
    contact_phone = models.CharField(max_length=20, blank=True, default='')
    tracking_number = models.CharField(max_length=50, blank=True, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.unit_price and self.product:
            self.unit_price = self.product.price
        if not self.total_price and self.unit_price:
            self.total_price = self.unit_price * self.quantity
        if not self.tracking_number:
            self.tracking_number = f"FF-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)

    @property
    def STATUS_CHOICES(self):
        return Order.STATUS_CHOICES

    def __str__(self):
        return f"Order #{self.id} - {self.product.name} ({self.buyer.username})"
