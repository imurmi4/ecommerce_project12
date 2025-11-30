from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Product, Order, UserProfile

# ----------------- SESSION / CART -----------------
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = request.session.get('cart', {})
    cart[str(product.id)] = cart.get(str(product.id), 0) + 1
    request.session['cart'] = cart
    return redirect('view_cart')

def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    if str(product_id) in cart:
        del cart[str(product_id)]
    request.session['cart'] = cart
    return redirect('view_cart')

def view_cart(request):
    cart = request.session.get('cart', {})
    products = Product.objects.filter(id__in=cart.keys())
    cart_items = [{'product': p, 'quantity': cart[str(p.id)], 'total_price': p.price * cart[str(p.id)]} for p in products]
    return render(request, 'cart.html', {'cart_items': cart_items})

# ----------------- PROFILE -----------------
@login_required
def profile_view(request):
    profile = request.user.userprofile
    return render(request, 'profile.html', {'profile': profile})

@login_required
def profile_update(request):
    profile = request.user.userprofile
    if request.method == 'POST':
        profile.phone = request.POST['phone']
        profile.address = request.POST['address']
        profile.save()
        return redirect('profile_view')
    return render(request, 'profile_update.html', {'profile': profile})

# ----------------- ORDERS -----------------
@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'order_history.html', {'orders': orders})

def is_admin(user):
    return user.is_staff

@login_required
@user_passes_test(is_admin)
def manage_orders(request):
    orders = Order.objects.all()
    return render(request, 'order_history.html', {'orders': orders})

@login_required
@user_passes_test(is_admin)
def update_order_status(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    if request.method == 'POST':
        order.status = request.POST['status']
        order.save()
        return redirect('manage_orders')

# ----------------- PRODUCT CRUD -----------------
@login_required
@user_passes_test(is_admin)
def product_create(request):
    if request.method == 'POST':
        Product.objects.create(
            name=request.POST['name'],
            price=request.POST['price'],
            description=request.POST['description'],
            stock=request.POST['stock'],
            image=request.FILES['image']
        )
        return redirect('product_create')
    return render(request, 'product_create.html')

from django.shortcuts import render
from .models import Product

def home(request):
    products = Product.objects.all()
    return render(request, 'home.html', {'products': products})