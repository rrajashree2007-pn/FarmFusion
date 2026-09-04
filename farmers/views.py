from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum
from marketplace.models import Product
from marketplace.forms import ProductForm
from orders.models import Order
from .models import Farmer, MarketPrice
from ai_module.prediction import predict_demand_and_price
from ai_module.recommendation import get_seasonal_recommendations


def get_farmer_instance(user):
    farmer, _ = Farmer.objects.get_or_create(
        user=user,
        defaults={
            'farmer_name': user.get_full_name() or user.username.capitalize(),
            'farm_location': getattr(user.profile, 'address', 'Local Region') or 'Local Region',
            'contact_number': getattr(user.profile, 'phone', '') or ''
        }
    )
    return farmer


@login_required
def farmer_dashboard(request):
    if getattr(request.user.profile, 'role', '') != 'FARMER' and not request.user.is_staff:
        messages.warning(request, "Please switch to a Farmer account to access the Farmer Dashboard.")
        return redirect('buyer_dashboard')

    farmer = get_farmer_instance(request.user)
    products = Product.objects.filter(farmer=farmer)
    orders = Order.objects.filter(product__farmer=farmer).select_related('buyer', 'product').order_by('-created_at')

    product_count = products.count()
    order_count = orders.count()
    sales_total = orders.filter(status__in=['CONFIRMED', 'SHIPPED', 'DELIVERED']).aggregate(total=Sum('total_price'))['total'] or 0.0

    return render(request, 'farmer/dashboard.html', {
        'farmer': farmer,
        'product_count': product_count,
        'order_count': order_count,
        'sales': f"{sales_total:,.2f}",
        'orders': orders[:8],
    })


@login_required
def add_product(request):
    farmer = get_farmer_instance(request.user)

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.farmer = farmer
            if not product.image and not product.image_file:
                # Default friendly fallback based on category
                category_icons = {
                    'Vegetables': 'https://images.unsplash.com/photo-1540420773420-3366772f4999?w=600&auto=format&fit=crop&q=80',
                    'Fruits': 'https://images.unsplash.com/photo-1619566636858-adf3ef46400b?w=600&auto=format&fit=crop&q=80',
                    'Grains': 'https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=600&auto=format&fit=crop&q=80',
                    'Pulses': 'https://images.unsplash.com/photo-1586201375761-83865001e31c?w=600&auto=format&fit=crop&q=80',
                    'Spices': 'https://images.unsplash.com/photo-1596040033229-a9821ebd058d?w=600&auto=format&fit=crop&q=80',
                    'Organic': 'https://images.unsplash.com/photo-1506484381205-f7945653044d?w=600&auto=format&fit=crop&q=80',
                    'Dairy': 'https://images.unsplash.com/photo-1550583724-b2692b85b150?w=600&auto=format&fit=crop&q=80',
                }
                product.image = category_icons.get(product.category, 'https://images.unsplash.com/photo-1500937386664-56d1dfef3854?w=600&auto=format&fit=crop&q=80')
            product.save()
            messages.success(request, f"'{product.name}' has been listed on the marketplace successfully!")
            return redirect('farmer_products')
    else:
        form = ProductForm()

    return render(request, 'farmer/add_product.html', {'form': form})


@login_required
def farmer_products(request):
    farmer = get_farmer_instance(request.user)
    products = Product.objects.filter(farmer=farmer).order_by('-created_at')
    return render(request, 'farmer/products.html', {'products': products})


@login_required
def delete_product(request, product_id):
    farmer = get_farmer_instance(request.user)
    product = get_object_or_404(Product, id=product_id, farmer=farmer)
    if request.method == 'POST':
        name = product.name
        product.delete()
        messages.success(request, f"Product '{name}' was deleted.")
    return redirect('farmer_products')


@login_required
def farmer_orders(request):
    farmer = get_farmer_instance(request.user)
    orders = Order.objects.filter(product__farmer=farmer).select_related('buyer', 'product').order_by('-created_at')

    if request.method == 'POST':
        order_id = request.POST.get('order_id')
        new_status = request.POST.get('status')
        order = get_object_or_404(Order, id=order_id, product__farmer=farmer)
        if new_status in dict(Order.STATUS_CHOICES):
            order.status = new_status
            order.save()
            messages.success(request, f"Order #{order.id} status updated to '{order.get_status_display()}'.")
        return redirect('farmer_orders')

    return render(request, 'farmer/orders.html', {'orders': orders})


def market_prices(request):
    prices = MarketPrice.objects.all().order_by('name')
    if not prices.exists():
        # Fallback benchmark mandi prices
        benchmark_prices = [
            {'name': 'Sharbati Wheat (Grade A)', 'price': 34.50, 'unit': 'kg'},
            {'name': 'Basmati Paddy / Rice', 'price': 85.00, 'unit': 'kg'},
            {'name': 'Organic Tomatoes (Hybrid)', 'price': 28.00, 'unit': 'kg'},
            {'name': 'Red Onion (Nashik Quality)', 'price': 32.00, 'unit': 'kg'},
            {'name': 'Yellow Potato (Agra)', 'price': 22.00, 'unit': 'kg'},
            {'name': 'Organic Turmeric (Salem)', 'price': 140.00, 'unit': 'kg'},
            {'name': 'Shimla Royal Apple', 'price': 160.00, 'unit': 'kg'},
            {'name': 'Mustard Seed / Sarson', 'price': 58.00, 'unit': 'kg'},
            {'name': 'Green Chilli (G4)', 'price': 45.00, 'unit': 'kg'},
            {'name': 'Alphonso Mango (Devgad)', 'price': 220.00, 'unit': 'kg'},
            {'name': 'Ginger (Fresh Organic)', 'price': 75.00, 'unit': 'kg'},
            {'name': 'Soybean (Black & Yellow)', 'price': 48.00, 'unit': 'kg'},
        ]
        return render(request, 'farmer/market_prices.html', {'prices': benchmark_prices})

    return render(request, 'farmer/market_prices.html', {'prices': prices})


@login_required
def ai_prediction(request):
    farmer = get_farmer_instance(request.user)
    products = Product.objects.filter(farmer=farmer)
    
    # If farmer has no products, fallback to all marketplace products so they can still test
    if not products.exists():
        products = Product.objects.all()

    result = None
    if request.method == 'POST':
        product_id = request.POST.get('product_id')
        if product_id:
            product = get_object_or_404(Product, id=product_id)
            result = predict_demand_and_price(product)

    seasonal_info = get_seasonal_recommendations()

    return render(request, 'farmer/ai_prediction.html', {
        'products': products,
        'result': result,
        'seasonal_info': seasonal_info,
    })
