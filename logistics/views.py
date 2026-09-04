from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from orders.models import Order


@login_required
def track_order(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    # Check authorization (buyer or farmer or staff)
    if not (request.user == order.buyer or (hasattr(request.user, 'farmer') and order.product.farmer == request.user.farmer) or request.user.is_staff):
        return redirect('home')

    # Define stage milestones
    stages = [
        {'title': 'Order Placed', 'icon': '📝', 'status': 'completed' if order.status in ['PENDING', 'CONFIRMED', 'SHIPPED', 'DELIVERED'] else 'pending', 'desc': 'Order created and payment acknowledged'},
        {'title': 'Farmer Confirmed', 'icon': '👨‍🌾', 'status': 'completed' if order.status in ['CONFIRMED', 'SHIPPED', 'DELIVERED'] else 'active' if order.status == 'PENDING' else 'pending', 'desc': 'Farmer accepted order and is harvesting/packing produce'},
        {'title': 'In Transit / Dispatched', 'icon': '🚚', 'status': 'completed' if order.status in ['SHIPPED', 'DELIVERED'] else 'active' if order.status == 'CONFIRMED' else 'pending', 'desc': 'Produce picked up by FarmFusion cold-chain logistics'},
        {'title': 'Delivered', 'icon': '📦', 'status': 'completed' if order.status == 'DELIVERED' else 'active' if order.status == 'SHIPPED' else 'pending', 'desc': 'Directly delivered fresh to customer doorstep'}
    ]

    return render(request, 'buyer/track_order.html', {
        'order': order,
        'stages': stages
    })
