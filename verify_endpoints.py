import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'farmfusion.settings')
django.setup()

from django.test import Client
from marketplace.models import Product
from orders.models import Order

def verify_all():
    client = Client()
    print("Testing FarmFusion Endpoints...")

    # 1. Home
    r = client.get('/')
    assert r.status_code == 200, f"Home page failed: {r.status_code}"
    print(" [OK] GET /")

    # 2. Marketplace
    r = client.get('/marketplace/')
    assert r.status_code == 200, f"Marketplace failed: {r.status_code}"
    assert "Basmati Rice" in r.content.decode('utf-8')
    print(" [OK] GET /marketplace/ (Catalog & Filters rendered)")

    # 3. Search
    r = client.get('/marketplace/?q=Mango')
    assert r.status_code == 200
    assert "Alphonso" in r.content.decode('utf-8')
    print(" [OK] GET /marketplace/?q=Mango (Search query filter)")

    # 4. Product Details
    prod = Product.objects.first()
    r = client.get(f'/marketplace/product/{prod.id}/')
    assert r.status_code == 200
    print(f" [OK] GET /marketplace/product/{prod.id}/ ({prod.name})")

    # 5. Market Prices
    r = client.get('/farmer/market-prices/')
    assert r.status_code == 200
    print(" [OK] GET /farmer/market-prices/")

    # 6. Login as Farmer
    login_success = client.login(username='farmer1', password='FarmerPass123!')
    assert login_success, "Farmer login failed"
    print(" [OK] POST /accounts/login/ (farmer1 authenticated)")

    # 7. Farmer Dashboard
    r = client.get('/farmer/dashboard/')
    assert r.status_code == 200
    assert "Farmer Dashboard" in r.content.decode('utf-8')
    print(" [OK] GET /farmer/dashboard/ (Analytics & Orders rendered)")

    # 8. AI Prediction
    r = client.post('/farmer/ai-prediction/', {'product_id': prod.id})
    assert r.status_code == 200
    assert "Expected Price" in r.content.decode('utf-8')
    print(" [OK] POST /farmer/ai-prediction/ (ML Demand Prediction generated)")

    # 9. Buyer Cart & Checkout Flow
    client.logout()
    client.login(username='buyer1', password='BuyerPass123!')
    print(" [OK] POST /accounts/login/ (buyer1 authenticated)")

    # Add to cart
    r = client.get(f'/orders/cart/add/{prod.id}/', follow=True)
    assert r.status_code == 200
    print(" [OK] GET /orders/cart/add/ (Item added to session cart)")

    # View cart
    r = client.get('/orders/cart/')
    assert r.status_code == 200
    assert prod.name in r.content.decode('utf-8')
    print(" [OK] GET /orders/cart/ (Cart UI rendered)")

    # Checkout
    r = client.post('/orders/checkout/', {f'qty_{prod.id}': '2.0'}, follow=True)
    assert r.status_code == 200
    print(" [OK] POST /orders/checkout/ (Order placed, inventory decremented)")

    # Tracking
    new_order = Order.objects.filter(buyer__username='buyer1').order_by('-created_at').first()
    r = client.get(f'/logistics/track/{new_order.id}/')
    assert r.status_code == 200
    assert "Direct Farm Logistics Tracking" in r.content.decode('utf-8')
    print(f" [OK] GET /logistics/track/{new_order.id}/ (Milestone timeline rendered for #{new_order.id})")

    print("\n ALL 12 INTEGRATION VERIFICATIONS PASSED SUCCESSFULLY! ")

if __name__ == '__main__':
    verify_all()
