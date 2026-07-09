from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import render, get_object_or_404, redirect
from .models import Category, Product


def register_page(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        if not username or not password:
            messages.error(request, 'Username and password are required.')
        elif password != confirm_password:
            messages.error(request, 'Passwords do not match.')
        elif User.objects.filter(username=username).exists():
            messages.error(request, 'This username is already registered. Please login.')
        else:
            User.objects.create_user(username=username, email=email, password=password)
            messages.success(request, 'Registration successful. Please login now.')
            return redirect('login')

    return render(request, 'store/register.html')


def login_page(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')

        messages.error(request, 'Invalid username or password.')

    return render(request, 'store/login.html')


def logout_user(request):
    logout(request)
    return redirect('login')


def home(request):
    query = request.GET.get('q', '')
    categories = Category.objects.all()
    products = Product.objects.filter(is_available=True)
    if query:
        products = products.filter(name__icontains=query)
    return render(request, 'store/home.html', {
        'categories': categories,
        'products': products,
        'query': query,
    })


def category_products(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    categories = Category.objects.all()
    products = Product.objects.filter(category=category, is_available=True)
    return render(request, 'store/home.html', {
        'categories': categories,
        'products': products,
        'selected_category': category,
        'query': '',
    })


def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id, is_available=True)
    return render(request, 'store/product_detail.html', {'product': product})


def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id, is_available=True)
    cart_data = request.session.get('cart', {})
    product_id_str = str(product.id)
    cart_data[product_id_str] = cart_data.get(product_id_str, 0) + 1
    request.session['cart'] = cart_data
    return redirect('cart')


def remove_from_cart(request, product_id):
    cart_data = request.session.get('cart', {})
    product_id_str = str(product_id)
    if product_id_str in cart_data:
        del cart_data[product_id_str]
    request.session['cart'] = cart_data
    return redirect('cart')


def cart(request):
    cart_data = request.session.get('cart', {})
    cart_items = []
    total = 0
    for product_id, quantity in cart_data.items():
        product = get_object_or_404(Product, id=product_id)
        subtotal = product.price * quantity
        total += subtotal
        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal,
        })
    return render(request, 'store/cart.html', {'cart_items': cart_items, 'total': total})

def payment(request):
    cart_data = request.session.get('cart', {})
    cart_items = []
    total = 0

    for product_id, quantity in cart_data.items():
        product = get_object_or_404(Product, id=product_id)
        subtotal = product.price * quantity
        total += subtotal
        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal,
        })

    if not cart_items:
        return redirect('cart')

    return render(request, 'store/payment.html', {'cart_items': cart_items, 'total': total})
