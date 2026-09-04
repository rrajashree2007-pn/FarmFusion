from django import forms
from marketplace.models import Product
from .models import Farmer, MarketPrice


class FarmerProfileForm(forms.ModelForm):
    class Meta:
        model = Farmer
        fields = ['farmer_name', 'farm_name', 'farm_location', 'experience_years', 'contact_number', 'organic_certified']
        widgets = {
            'farmer_name': forms.TextInput(attrs={'class': 'form-control'}),
            'farm_name': forms.TextInput(attrs={'class': 'form-control'}),
            'farm_location': forms.TextInput(attrs={'class': 'form-control'}),
            'experience_years': forms.NumberInput(attrs={'class': 'form-control'}),
            'contact_number': forms.TextInput(attrs={'class': 'form-control'}),
            'organic_certified': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
