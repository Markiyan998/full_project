
from django.shortcuts import render, redirect
from .models import Category, Product

def home(request):
    categories = Category.objects.all()
    return render(request, 'shop/home.html', {'categories': categories})

def about(request):
    return render(request, 'shop/about.html')

def add_to_cart(request, product_id):
    product = Product.objects.get(id=product_id)
    cart = request.session.get('cart', {})

    quantity = int(request.POST.get('quantity', 1))
    product_id_str = str(product_id)

    if product_id_str in cart:
        cart[product_id_str]['quantity'] += quantity
    else:
        cart[product_id_str] = {
            'name': product.name,
            'price': float(product.price),
            'quantity': quantity,
        }

    request.session['cart'] = cart
    return redirect('cart')

def cart_view(request):
    cart = request.session.get('cart', {})
    total = sum(item['price'] * item['quantity'] for item in cart.values())
    total = round(total, 2)
    return render(request, 'shop/cart.html', {'cart': cart, 'total': total})

def checkout(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        request.session['cart'] = {}
        return render(request, 'shop/thankyou.html', {'name': name})
    return redirect('cart')

def contacts(request):
    return render(request, 'shop/contacts.html')
