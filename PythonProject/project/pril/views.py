from django.shortcuts import render, redirect
from django.db.models import Q
from .models import User, Product
from decimal import Decimal

def guest_products(request):
    products = Product.objects.all()

    for product in products:
        if product.discount > 0:
            product.final_price = product.price - (
                product.price * Decimal(product.discount) / 100
            )
        else:
            product.final_price = product.price

    return render(request, 'guest.html', {
        'products': products
    })

def login_view(request):
    if request.method == 'POST':
        login = request.POST.get('login')
        password = request.POST.get('password')

        try:
            user = User.objects.get(login=login, password=password)
            role_name = user.role.name

            if role_name == 'Администратор':
                return redirect('admin_page')
            elif role_name == 'Менеджер':
                return redirect('manager_page')
            elif role_name == 'Авторизированный клиент':
                return redirect('client_page')
            else:
                return redirect('login')

        except User.DoesNotExist:
            return render(request, 'login.html', {'error': 'Неверный логин или пароль'})

    return render(request, 'login.html')


def admin_page(request):
    products = Product.objects.all()

def manager_page(request):
    products = Product.objects.all()

def client_page(request):
    return render(request, 'client.html')