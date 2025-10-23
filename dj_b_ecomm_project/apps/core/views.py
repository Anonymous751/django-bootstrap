from django.shortcuts import render
from . import forms
<<<<<<< HEAD


# Create your views here.
def homepage_view(request):
    return render(request, "home.html")
=======
from apps.shop.models import Product
from apps.cart.models import CartItem


def homepage_view(request):
    # Cart
    if request.user.is_authenticated:
        cart_items = CartItem.objects.filter(user=request.user)
        cart_total = sum(item.total_price for item in cart_items)
    else:
        cart_items = []
        cart_total = 0

    # Products
    featured_products = Product.objects.filter(is_featured=True)
    trending_products = Product.objects.filter(is_trending=True)
    new_comers = Product.objects.order_by('-created_at')[:10]

    context = {
        'cart_items': cart_items,
        'cart_total': cart_total,
        'featured_products': featured_products,
        'trending_products': trending_products,
        'new_comers': new_comers,
    }
    return render(request, 'home.html', context)
>>>>>>> 6a671d0 (All Product and Cart Features Done...)

def about_view(request):
    return render(request, 'about.html')

def contact_view(request):
    if request.method == 'POST':
        form = forms.ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'contact.html', {
                'form': forms.ContactForm(),  # empty form after saving
                'success': True
            })
    else:
        form = forms.ContactForm()

    # ✅ Always return a response, even for GET
    return render(request, 'contact.html', {'form': form})