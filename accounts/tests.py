from decimal import Decimal
from django.test import TestCase, Client
from django.contrib.auth.models import User
from accounts.models import UserProfile
from farmers.models import Farmer, MarketPrice
from marketplace.models import Product
from orders.models import Order
from ai_module.prediction import predict_demand_and_price
from ai_module.recommendation import get_seasonal_recommendations


class FarmFusionComprehensiveTests(TestCase):
    def setUp(self):
        self.client = Client()
        
        # Farmer
        self.farmer_user = User.objects.create_user(username='testfarmer', password='password123', email='farmer@test.com')
        self.farmer_profile, _ = UserProfile.objects.get_or_create(user=self.farmer_user)
        self.farmer_profile.role = 'FARMER'
        self.farmer_profile.phone = '9876543210'
        self.farmer_profile.address = 'Punjab'
        self.farmer_profile.save()

        self.farmer = Farmer.objects.create(
            user=self.farmer_user,
            farmer_name='Test Farmer',
            farm_name='Organic Acres',
            farm_location='Punjab',
            contact_number='9876543210'
        )

        # Buyer
        self.buyer_user = User.objects.create_user(username='testbuyer', password='password123', email='buyer@test.com')
        self.buyer_profile, _ = UserProfile.objects.get_or_create(user=self.buyer_user)
        self.buyer_profile.role = 'BUYER'
        self.buyer_profile.phone = '9123456789'
        self.buyer_profile.address = 'Bengaluru'
        self.buyer_profile.save()

        # Product
        self.product = Product.objects.create(
            farmer=self.farmer,
            name='Fresh Organic Wheat',
            category='Grains',
            price=Decimal('40.00'),
            quantity=Decimal('100.00'),
            unit='kg',
            description='Pure organic wheat'
        )

    def test_home_page(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'FarmFusion')

    def test_marketplace_page_and_search(self):
        response = self.client.get('/marketplace/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Fresh Organic Wheat')

        # Search filter
        search_res = self.client.get('/marketplace/?q=Wheat')
        self.assertEqual(search_res.status_code, 200)
        self.assertContains(search_res, 'Fresh Organic Wheat')

    def test_product_detail(self):
        response = self.client.get(f'/marketplace/product/{self.product.id}/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Fresh Organic Wheat')
        self.assertContains(response, 'Test Farmer')

    def test_cart_and_checkout_flow(self):
        self.client.login(username='testbuyer', password='password123')
        
        # Add to cart
        add_res = self.client.get(f'/orders/cart/add/{self.product.id}/', follow=True)
        self.assertEqual(add_res.status_code, 200)

        # View cart
        cart_res = self.client.get('/orders/cart/')
        self.assertEqual(cart_res.status_code, 200)
        self.assertContains(cart_res, 'Fresh Organic Wheat')

        # Checkout POST
        checkout_res = self.client.post('/orders/checkout/', {
            f'qty_{self.product.id}': '5.0'
        }, follow=True)
        self.assertEqual(checkout_res.status_code, 200)

        # Verify stock decreased
        self.product.refresh_from_db()
        self.assertEqual(self.product.quantity, Decimal('95.00'))

        # Verify order created
        order = Order.objects.filter(buyer=self.buyer_user).first()
        self.assertIsNotNone(order)
        self.assertEqual(order.quantity, Decimal('5.00'))
        self.assertEqual(order.total_price, Decimal('200.00'))

        # Track order
        track_res = self.client.get(f'/logistics/track/{order.id}/')
        self.assertEqual(track_res.status_code, 200)
        self.assertContains(track_res, order.tracking_number)

    def test_farmer_dashboard_and_ai_prediction(self):
        self.client.login(username='testfarmer', password='password123')

        # Dashboard
        dash_res = self.client.get('/farmer/dashboard/')
        self.assertEqual(dash_res.status_code, 200)
        self.assertContains(dash_res, 'Test Farmer')

        # AI Prediction view
        ai_res = self.client.post('/farmer/ai-prediction/', {
            'product_id': self.product.id
        })
        self.assertEqual(ai_res.status_code, 200)
        self.assertContains(ai_res, 'Expected Price')

        # Direct AI module test
        prediction = predict_demand_and_price(self.product)
        self.assertIn('demand', prediction)
        self.assertIn('expected_price', prediction)
        self.assertIn('recommendation', prediction)

        recs = get_seasonal_recommendations()
        self.assertIn('season', recs)
        self.assertTrue(len(recs['top_crops']) > 0)

    def test_farmer_orders_view_and_status_update(self):
        # Create an order
        order = Order.objects.create(
            buyer=self.buyer_user,
            product=self.product,
            quantity=Decimal('2.00'),
            unit_price=self.product.price,
            total_price=Decimal('80.00'),
            status='PENDING'
        )

        self.client.login(username='testfarmer', password='password123')
        response = self.client.get('/farmer/orders/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Farmer Orders')
        self.assertContains(response, 'Fresh Organic Wheat')

        # Status update POST
        post_res = self.client.post('/farmer/orders/', {
            'order_id': order.id,
            'status': 'CONFIRMED'
        }, follow=True)
        self.assertEqual(post_res.status_code, 200)
        
        order.refresh_from_db()
        self.assertEqual(order.status, 'CONFIRMED')
