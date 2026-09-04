from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import UserProfile
from .forms import UserRegistrationForm


def register_view(request):
    if request.user.is_authenticated:
        if getattr(request.user.profile, 'role', '') == 'FARMER':
            return redirect('farmer_dashboard')
        return redirect('buyer_dashboard')

    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            role = form.cleaned_data['role']
            phone = form.cleaned_data.get('phone', '')
            address = form.cleaned_data.get('address', '')

            user = User.objects.create_user(username=username, email=email, password=password)
            profile, _ = UserProfile.objects.get_or_create(user=user)
            profile.role = role
            profile.phone = phone
            profile.address = address
            profile.save()

            if role == 'FARMER':
                from farmers.models import Farmer
                Farmer.objects.get_or_create(
                    user=user,
                    defaults={
                        'farmer_name': username.capitalize(),
                        'contact_number': phone,
                        'farm_location': address or 'Local Farm'
                    }
                )

            messages.success(request, f"Welcome to FarmFusion, {username}! Your {role.lower()} account is ready.")
            login(request, user)

            if role == 'FARMER':
                return redirect('farmer_dashboard')
            return redirect('marketplace')
    else:
        form = UserRegistrationForm()

    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        if getattr(request.user.profile, 'role', '') == 'FARMER':
            return redirect('farmer_dashboard')
        return redirect('marketplace')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            
            next_url = request.GET.get('next')
            if next_url:
                return redirect(next_url)

            role = getattr(user.profile, 'role', 'BUYER')
            if role == 'FARMER':
                return redirect('farmer_dashboard')
            return redirect('marketplace')
        else:
            messages.error(request, "Invalid username or password. Please try again.")

    return render(request, 'accounts/login.html')


def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out successfully.")
    return redirect('home')


@login_required
def profile_view(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        address = request.POST.get('address', '').strip()

        if email:
            request.user.email = email
            request.user.save()

        profile.phone = phone
        profile.address = address
        profile.save()

        if profile.role == 'FARMER' and hasattr(request.user, 'farmer'):
            farmer = request.user.farmer
            farmer.contact_number = phone
            farmer.farm_location = address
            farmer.save()

        messages.success(request, "Your profile has been updated successfully!")
        return redirect('profile')

    return render(request, 'accounts/profile.html', {
        'profile': profile,
        'user': request.user
    })
