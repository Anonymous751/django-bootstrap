<<<<<<< HEAD
from django.shortcuts import render

# Create your views here.
=======
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.http import require_POST
from apps.cart.models import CartItem
from .models import Product
from django.shortcuts import render, redirect




def add_to_cart(request):
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Login required'}, status=403)

    product_id = request.GET.get('product_id')
    product = get_object_or_404(Product, id=product_id)

    cart_item, created = CartItem.objects.get_or_create(
    user=request.user,
    product=product,
    defaults={'quantity': 1}  # new items always start with 1
)

    cart_items = CartItem.objects.filter(user=request.user)
    cart_data = [
        {
            'id': item.id,
            'name': item.product.name,
            'quantity': item.quantity,
            'total_price': float(item.product.price) * item.quantity,
            'image': item.product.images.url if item.product.images else '',
        }
        for item in cart_items
    ]

    cart_total = sum(float(i.product.price) * i.quantity for i in cart_items)
    cart_count = cart_items.count()

    # NEW: create new_item for frontend
    new_item = {
        'id': cart_item.id,
        'name': cart_item.product.name,
        'quantity': cart_item.quantity,
        'total_price': float(cart_item.product.price) * cart_item.quantity,
        'image': cart_item.product.images.url if cart_item.product.images else '',
    }

    return JsonResponse({
        'success': True,
        'message': f'{product.name} added to cart!',
        'cart_items': cart_data,
        'cart_total': cart_total,
        'cart_count': cart_count,
        'new_item': new_item,  # ✅ added
    })


def update_cart_item(request):
    if request.method == "POST" and request.user.is_authenticated:
        item_id = request.POST.get("item_id")
        action = request.POST.get("action")

        cart_item = get_object_or_404(CartItem, id=item_id, user=request.user)

        if action == "increase":
            cart_item.quantity += 1
            cart_item.save()
            message = "Quantity increased!"
        elif action == "decrease":
            cart_item.quantity -= 1
            if cart_item.quantity <= 0:
                cart_item.delete()
                message = "Item removed from cart!"
            else:
                cart_item.save()
                message = "Quantity decreased!"
        else:
            message = ""

        # Prepare response
        cart_items = CartItem.objects.filter(user=request.user)
        cart_list = [{
            "id": item.id,
            "name": item.product.name,
            "quantity": item.quantity,
            "total_price": float(item.total_price),
            "image": item.product.images.url
        } for item in cart_items]

        cart_total = sum(item.total_price for item in cart_items)
        cart_count = cart_items.count()  # total unique items

        return JsonResponse({
            "success": True,
            "cart_items": cart_list,
            "cart_total": float(cart_total),
            "cart_count": cart_count,
            "message": message
        })
    return JsonResponse({"success": False}, status=400)


def get_cart_data(request):
    cart_items = CartItem.objects.filter(user=request.user)
    cart_list = [{
        'id': item.id,
        'name': item.product.name,
        'quantity': item.quantity,
        'total_price': item.total_price,
        'image': item.product.images.url
    } for item in cart_items]

    cart_total = sum(item.total_price for item in cart_items)
    cart_count = sum(item.quantity for item in cart_items)

    return JsonResponse({
        'success': True,
        'cart_items': cart_list,
        'cart_total': cart_total,
        'cart_count': cart_count
    })


def checkout_view(request):
    if not request.user.is_authenticated:
        return redirect('login')

    cart_items = CartItem.objects.filter(user=request.user)
    items_with_total = []
    cart_total = 0

    for item in cart_items:
        total_price = item.product.price * item.quantity
        cart_total += total_price
        items_with_total.append({
            'id': item.id,
            'product': item.product,
            'quantity': item.quantity,
            'total_price': total_price
        })

    return render(request, 'components/checkout.html', {
        'cart_items': items_with_total,
        'cart_total': cart_total
    })
>>>>>>> 6a671d0 (All Product and Cart Features Done...)
