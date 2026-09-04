from django.contrib import admin
from .models import Farmer, MarketPrice


@admin.register(Farmer)
class FarmerAdmin(admin.ModelAdmin):
    list_display = ('farmer_name', 'farm_name', 'farm_location', 'contact_number', 'organic_certified', 'created_at')
    search_fields = ('farmer_name', 'farm_name', 'farm_location', 'user__username')


@admin.register(MarketPrice)
class MarketPriceAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'unit', 'trend', 'change_percentage', 'updated_at')
    list_filter = ('category', 'trend')
    search_fields = ('name', 'category')
