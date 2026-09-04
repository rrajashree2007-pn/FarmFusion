from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from .models import Product
from orders.models import Order


def marketplace_view(request):
    q = request.GET.get('q', '').strip()
    selected_category = request.GET.get('category', '').strip()

    products = Product.objects.filter(is_available=True, quantity__gt=0).select_related('farmer')

    if q:
        products = products.filter(
            Q(name__icontains=q) |
            Q(description__icontains=q) |
            Q(category__icontains=q) |
            Q(farmer__farmer_name__icontains=q) |
            Q(farmer__farm_location__icontains=q)
        )

    if selected_category:
        products = products.filter(category__iexact=selected_category)

    # All unique categories
    db_categories = list(Product.objects.values_list('category', flat=True).distinct())
    default_categories = ['Vegetables', 'Fruits', 'Grains', 'Pulses', 'Spices', 'Organic', 'Dairy']
    all_categories = sorted(list(set(db_categories + default_categories)))

    return render(request, 'buyer/marketplace.html', {
        'products': products,
        'q': q,
        'categories': all_categories,
        'selected_category': selected_category
    })


def product_details(request, product_id):
    product = get_object_or_404(Product.objects.select_related('farmer'), id=product_id)
    return render(request, 'buyer/product_details.html', {
        'product': product
    })


@login_required
def buyer_dashboard(request):
    orders = Order.objects.filter(buyer=request.user).select_related('product', 'product__farmer').order_by('-created_at')
    order_count = orders.count()

    return render(request, 'buyer/dashboard.html', {
        'order_count': order_count,
        'orders': orders[:5],
    })
