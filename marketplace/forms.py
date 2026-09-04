from django import forms
from .models import Product


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'category', 'price', 'quantity', 'unit', 'description', 'image', 'image_file']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Organic Basmati Rice'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Price per unit (₹)'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Available quantity'}),
            'unit': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'kg, quintal, bunch, crate'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Harvest date, quality, organic certification details...'}),
            'image': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Paste image URL or leave blank'}),
            'image_file': forms.FileInput(attrs={'class': 'form-control'}),
        }
