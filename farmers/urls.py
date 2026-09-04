from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.farmer_dashboard, name='farmer_dashboard'),
    path('products/', views.farmer_products, name='farmer_products'),
    path('products/add/', views.add_product, name='add_product'),
    path('products/delete/<int:product_id>/', views.delete_product, name='delete_product'),
    path('orders/', views.farmer_orders, name='farmer_orders'),
    path('market-prices/', views.market_prices, name='market_prices'),
    path('ai-prediction/', views.ai_prediction, name='ai_prediction'),
]
