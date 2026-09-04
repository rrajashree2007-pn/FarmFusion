from decimal import Decimal
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from accounts.models import UserProfile
from farmers.models import Farmer, MarketPrice
from marketplace.models import Product
from orders.models import Order


class Command(BaseCommand):
    help = 'Seeds initial demo data for FarmFusion including users, products, orders, and market prices.'

    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE("🌱 Seeding FarmFusion initial data..."))

        # 1. Superuser
        admin_user, _ = User.objects.get_or_create(username='admin', defaults={'email': 'admin@farmfusion.ag', 'is_staff': True, 'is_superuser': True})
        admin_user.set_password('AdminPass123!')
        admin_user.save()
        admin_profile, _ = UserProfile.objects.get_or_create(user=admin_user)
        admin_profile.role = 'FARMER'
        admin_profile.save()

        # 2. Demo Farmer User
        farmer_user, _ = User.objects.get_or_create(username='farmer1', defaults={'email': 'ramesh@kisanmail.in', 'first_name': 'Ramesh', 'last_name': 'Kumar'})
        farmer_user.set_password('FarmerPass123!')
        farmer_user.save()
        farmer_profile, _ = UserProfile.objects.get_or_create(user=farmer_user)
        farmer_profile.role = 'FARMER'
        farmer_profile.phone = '+91 98765 43210'
        farmer_profile.address = 'Green Fields Farm, Village Nabha, Patiala, Punjab'
        farmer_profile.save()

        farmer_obj, _ = Farmer.objects.get_or_create(
            user=farmer_user,
            defaults={
                'farmer_name': 'Ramesh Kumar',
                'farm_name': 'Kisan Krishi Organic Farm',
                'farm_location': 'Patiala, Punjab',
                'experience_years': 14,
                'contact_number': '+91 98765 43210',
                'organic_certified': True,
            }
        )

        # 3. Demo Buyer User
        buyer_user, _ = User.objects.get_or_create(username='buyer1', defaults={'email': 'priya.sharma@example.com', 'first_name': 'Priya', 'last_name': 'Sharma'})
        buyer_user.set_password('BuyerPass123!')
        buyer_user.save()
        buyer_profile, _ = UserProfile.objects.get_or_create(user=buyer_user)
        buyer_profile.role = 'BUYER'
        buyer_profile.phone = '+91 91234 56789'
        buyer_profile.address = 'Flat 402, Green Glen Layout, Bellandur, Bengaluru, Karnataka'
        buyer_profile.save()

        # 4. Products
        demo_products = [
            {
                'name': 'Organic Basmati Rice (1121 Extra Long)',
                'category': 'Grains',
                'price': Decimal('95.00'),
                'quantity': Decimal('450.00'),
                'unit': 'kg',
                'description': 'Aged 2 years, naturally aromatic, single-origin long grain basmati rice harvested directly from Punjab fertile alluvial plains.',
                'image': 'https://images.unsplash.com/photo-1586201375761-83865001e31c?w=700&auto=format&fit=crop&q=80',
            },
            {
                'name': 'Farm Fresh Desi Tomatoes',
                'category': 'Vegetables',
                'price': Decimal('26.00'),
                'quantity': Decimal('200.00'),
                'unit': 'kg',
                'description': 'Vine-ripened, naturally sweet and tangy country tomatoes harvested this morning without chemical pesticides.',
                'image': 'https://images.unsplash.com/photo-1540420773420-3366772f4999?w=700&auto=format&fit=crop&q=80',
            },
            {
                'name': 'Nashik Red Onions (Medium Size)',
                'category': 'Vegetables',
                'price': Decimal('32.00'),
                'quantity': Decimal('350.00'),
                'unit': 'kg',
                'description': 'Firm, pungent, top-grade red onions with high dry matter content, directly sourced from Nashik farmer cooperatives.',
                'image': 'https://images.unsplash.com/photo-1618512496248-a07fe83aa8cb?w=700&auto=format&fit=crop&q=80',
            },
            {
                'name': 'Sharbati Gold Wheat Grain',
                'category': 'Grains',
                'price': Decimal('36.00'),
                'quantity': Decimal('600.00'),
                'unit': 'kg',
                'description': 'The crown jewel of wheat grains. Heavy, lustrous golden grains that produce the softest rotis with high dietary fiber.',
                'image': 'https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=700&auto=format&fit=crop&q=80',
            },
            {
                'name': 'Shimla Royal Apple Box (5 kg)',
                'category': 'Fruits',
                'price': Decimal('160.00'),
                'quantity': Decimal('85.00'),
                'unit': 'kg',
                'description': 'Crisp, juicy mountain apples hand-picked at 7000 ft altitude in Himachal Pradesh orchards. Wax-free.',
                'image': 'https://images.unsplash.com/photo-1619566636858-adf3ef46400b?w=700&auto=format&fit=crop&q=80',
            },
            {
                'name': 'Organic Salem Turmeric Powder',
                'category': 'Spices',
                'price': Decimal('145.00'),
                'quantity': Decimal('120.00'),
                'unit': 'kg',
                'description': 'High curcumin content (>5.2%), sun-dried and stone-ground organic turmeric roots with natural medicinal potency.',
                'image': 'https://images.unsplash.com/photo-1596040033229-a9821ebd058d?w=700&auto=format&fit=crop&q=80',
            },
            {
                'name': 'Devgad Alphonso Mangoes (Grade A)',
                'category': 'Fruits',
                'price': Decimal('240.00'),
                'quantity': Decimal('150.00'),
                'unit': 'kg',
                'description': 'GI-tagged authentic Devgad Hapus mangoes. Naturally tree-ripened without calcium carbide for unmatched fragrance and sweetness.',
                'image': 'https://images.unsplash.com/photo-1553279768-865429fa0078?w=700&auto=format&fit=crop&q=80',
            },
            {
                'name': 'Organic Yellow Moong Dal (Unpolished)',
                'category': 'Pulses',
                'price': Decimal('125.00'),
                'quantity': Decimal('180.00'),
                'unit': 'kg',
                'description': 'Traditional unpolished split yellow lentils. Rich in protein, unadulterated, and easy to digest.',
                'image': 'https://images.unsplash.com/photo-1586201375761-83865001e31c?w=700&auto=format&fit=crop&q=80',
            },
            {
                'name': 'Fresh Tender Green Peas',
                'category': 'Vegetables',
                'price': Decimal('48.00'),
                'quantity': Decimal('110.00'),
                'unit': 'kg',
                'description': 'Sweet, tender whole pea pods freshly picked from winter gardens, perfect for direct home cooking.',
                'image': 'https://images.unsplash.com/photo-1506484381205-f7945653044d?w=700&auto=format&fit=crop&q=80',
            },
            {
                'name': 'Pure Gir Cow A2 Cultured Ghee',
                'category': 'Dairy',
                'price': Decimal('850.00'),
                'quantity': Decimal('40.00'),
                'unit': 'kg',
                'description': 'Made using the traditional Vedic Bilona method from grass-fed indigenous Gir cows. Golden, aromatic, and nutrient-rich.',
                'image': 'https://images.unsplash.com/photo-1550583724-b2692b85b150?w=700&auto=format&fit=crop&q=80',
            }
        ]

        created_products = []
        for pdata in demo_products:
            prod, _ = Product.objects.get_or_create(
                farmer=farmer_obj,
                name=pdata['name'],
                defaults=pdata
            )
            created_products.append(prod)

        # 5. Market Benchmark Mandi Prices
        benchmark_prices = [
            ('Sharbati Wheat (Grade A)', 'Grains', Decimal('34.50'), 'kg', 'UP', 2.4),
            ('Basmati Paddy / Rice (1121)', 'Grains', Decimal('88.00'), 'kg', 'UP', 4.1),
            ('Organic Tomatoes (Hybrid)', 'Vegetables', Decimal('28.00'), 'kg', 'DOWN', -5.2),
            ('Red Onion (Nashik Quality)', 'Vegetables', Decimal('32.50'), 'kg', 'UP', 6.8),
            ('Yellow Potato (Agra)', 'Vegetables', Decimal('22.00'), 'kg', 'STABLE', 0.5),
            ('Organic Salem Turmeric', 'Spices', Decimal('142.00'), 'kg', 'UP', 3.0),
            ('Shimla Royal Apple', 'Fruits', Decimal('165.00'), 'kg', 'STABLE', 1.2),
            ('Mustard Seed / Sarson', 'Grains', Decimal('58.00'), 'kg', 'UP', 2.1),
            ('Green Chilli (G4)', 'Vegetables', Decimal('45.00'), 'kg', 'DOWN', -3.5),
            ('Devgad Alphonso Mango', 'Fruits', Decimal('235.00'), 'kg', 'UP', 8.5),
            ('Ginger (Fresh Organic)', 'Vegetables', Decimal('78.00'), 'kg', 'UP', 4.0),
            ('Soybean (Black & Yellow)', 'Pulses', Decimal('49.50'), 'kg', 'DOWN', -1.8),
        ]

        for name, cat, price, unit, trend, chg in benchmark_prices:
            MarketPrice.objects.update_or_create(
                name=name,
                defaults={
                    'category': cat,
                    'price': price,
                    'unit': unit,
                    'trend': trend,
                    'change_percentage': chg,
                }
            )

        # 6. Sample Initial Orders
        if created_products:
            sample_product = created_products[0]
            Order.objects.get_or_create(
                buyer=buyer_user,
                product=sample_product,
                defaults={
                    'quantity': Decimal('10.00'),
                    'unit_price': sample_product.price,
                    'total_price': Decimal('10.00') * sample_product.price,
                    'status': 'SHIPPED',
                    'shipping_address': buyer_profile.address,
                    'contact_phone': buyer_profile.phone,
                }
            )

        self.stdout.write(self.style.SUCCESS("✅ FarmFusion demo database initialized successfully!"))
        self.stdout.write(self.style.SUCCESS(f"  Farmer Account: farmer1 / FarmerPass123!"))
        self.stdout.write(self.style.SUCCESS(f"  Buyer Account:  buyer1  / BuyerPass123!"))
        self.stdout.write(self.style.SUCCESS(f"  Admin Account:  admin   / AdminPass123!"))
