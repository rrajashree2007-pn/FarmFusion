from django.urls import path
from . import views

urlpatterns = [
    path('', views.marketplace_view, name='marketplace'),
    path('product/<int:product_id>/', views.product_details, name='product_details'),
    path('dashboard/', views.buyer_dashboard, name='buyer_dashboard'),
]
