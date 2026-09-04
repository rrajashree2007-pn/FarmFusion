from decimal import Decimal
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from marketplace.models import Product
from .models import Order


def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id, is_available=True)
    cart = request.session.get('cart', [])

    if product_id not in cart:
        cart.append(product_id)
        request.session['cart'] = cart
        messages.success(request, f"'{product.name}' was added to your cart!")
    else:
        messages.info(request, f"'{product.name}' is already in your cart.")

    next_url = request.GET.get('next')
    if next_url:
        return redirect(next_url)
    return redirect('cart')


def remove_from_cart(request, product_id):
    cart = request.session.get('cart', [])
    if product_id in cart:
        cart.remove(product_id)
        request.session['cart'] = cart
        messages.info(request, "Product removed from cart.")
    return redirect('cart')


def cart_view(request):
    cart_ids = request.session.get('cart', [])
    products = Product.objects.filter(id__in=cart_ids, is_available=True).select_related('farmer')
    
    total = sum(p.price for p in products)
    
    return render(request, 'buyer/cart.html', {
        'products': products,
        'total': total
    })


@login_required
def checkout_view(request):
    cart_ids = request.session.get('cart', [])
    products = Product.objects.filter(id__in=cart_ids, is_available=True).select_related('farmer')

    if not products.exists():
        messages.warning(request, "Your cart is currently empty.")
        return redirect('marketplace')

    if request.method == 'POST':
        user = request.user
        profile = getattr(user, 'profile', None)
        shipping_address = (profile.address if profile else '') or 'Customer Address'
        contact_phone = (profile.phone if profile else '') or ''

        created_orders = []
        for product in products:
            qty_input = request.POST.get(f'qty_{product.id}', '1')
            try:
                qty = Decimal(str(qty_input))
                if qty <= 0:
                    qty = Decimal('1.0')
            except Exception:
                qty = Decimal('1.0')

            # Stock check
            if qty > product.quantity:
                qty = product.quantity

            if qty > 0:
                # Deduct stock
                product.quantity = max(Decimal('0.0'), product.quantity - qty)
                if product.quantity == 0:
                    product.is_available = False
                product.save()

                # Create order
                total_amount = qty * product.price
                order = Order.objects.create(
                    buyer=user,
                    product=product,
                    quantity=qty,
                    unit_price=product.price,
                    total_price=total_amount,
                    shipping_address=shipping_address,
                    contact_phone=contact_phone,
                    status='PENDING'
                )
                created_orders.append(order)

        request.session['cart'] = []
        messages.success(request, f"🎉 Order placed successfully for {len(created_orders)} item(s)! Farm fresh produce will be dispatched directly from the farm.")
        return redirect('buyer_orders')

    total = sum(p.price for p in products)
    return render(request, 'buyer/checkout.html', {
        'products': products,
        'total': total
    })


@login_required
def buyer_orders_view(request):
    orders = Order.objects.filter(buyer=request.user).select_related('product', 'product__farmer').order_by('-created_at')
    return render(request, 'buyer/orders.html', {
        'orders': orders
    })
