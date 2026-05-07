import json
import requests
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from .models import Order, OrderItem
from menu.models import MenuItem


def send_telegram_notification(order):
    """Yangi buyurtma haqida Telegramga xabar yuborish"""
    try:
        bot_token = settings.TELEGRAM_BOT_TOKEN
        chat_id = settings.TELEGRAM_CHAT_ID

        if not bot_token or bot_token == 'YOUR_BOT_TOKEN_HERE':
            return

        user = order.user
        full_name = f"{user.first_name} {user.last_name}".strip() or user.phone

        order_type_emoji = "🚗" if order.order_type == "delivery" else "🏃"
        order_type_text = "Yetkazib berish" if order.order_type == "delivery" else "Olib ketish"

        items_text = ""
        for i, oi in enumerate(order.items.all(), 1):
            items_text += f"  {i}. {oi.menu_item.name_uz} — {oi.quantity} ta × {int(oi.price):,} UZS\n"

        address_line = ""
        if order.order_type == "delivery" and order.address:
            address_line = f"\n📍 *Manzil:* {order.address}"

        comment_line = ""
        if order.comment:
            comment_line = f"\n💬 *Izoh:* {order.comment}"

        message = (
            f"🆕 *YANGI BUYURTMA #{order.id}*\n"
            f"{'━' * 28}\n"
            f"👤 *Mijoz:* {full_name}\n"
            f"📞 *Telefon:* {user.phone}"
            f"{address_line}"
            f"\n\n{order_type_emoji} *Turi:* {order_type_text}\n"
            f"{'━' * 28}\n"
            f"🛒 *Buyurtma tarkibi:*\n"
            f"{items_text}"
            f"{'━' * 28}\n"
            f"💰 *Jami summa:* {int(order.total_price):,} UZS"
            f"{comment_line}"
        )

        url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
        requests.post(url, json={
            "chat_id": chat_id,
            "text": message,
            "parse_mode": "Markdown"
        }, timeout=5)
    except Exception as e:
        print(f"Telegram xabar yuborishda xato: {e}")


def get_cart(request):
    cart = request.session.get('cart', {})
    lang = request.session.get('lang', 'uz')
    items = []
    total = 0
    for item_id, qty in cart.items():
        try:
            mi = MenuItem.objects.get(id=int(item_id))
            subtotal = int(mi.price) * qty
            total += subtotal
            items.append({
                'id': mi.id,
                'name': mi.get_name(lang),
                'price': int(mi.price),
                'price_formatted': mi.price_formatted,
                'quantity': qty,
                'subtotal': subtotal,
                'image': mi.image.url if mi.image else '/static/img/no-food.png',
                'weight': mi.weight,
            })
        except MenuItem.DoesNotExist:
            pass
    return JsonResponse({'items': items, 'total': total})


@csrf_exempt
@require_POST
def update_cart(request):
    data = json.loads(request.body)
    item_id = str(data.get('item_id'))
    action = data.get('action')  # add, remove, set
    qty = data.get('qty', 1)
    
    cart = request.session.get('cart', {})
    
    if action == 'add':
        cart[item_id] = cart.get(item_id, 0) + qty
    elif action == 'remove':
        if item_id in cart:
            cart[item_id] = cart[item_id] - 1
            if cart[item_id] <= 0:
                del cart[item_id]
    elif action == 'set':
        if qty <= 0:
            cart.pop(item_id, None)
        else:
            cart[item_id] = qty
    elif action == 'delete':
        cart.pop(item_id, None)
    elif action == 'clear':
        cart = {}
    
    request.session['cart'] = cart
    request.session.modified = True
    
    total_qty = sum(cart.values())
    total_price = 0
    lang = request.session.get('lang', 'uz')
    for iid, q in cart.items():
        try:
            mi = MenuItem.objects.get(id=int(iid))
            total_price += int(mi.price) * q
        except:
            pass
    
    return JsonResponse({'success': True, 'total_qty': total_qty, 'total_price': total_price})


@csrf_exempt
@require_POST
def place_order(request):
    if not request.user.is_authenticated:
        return JsonResponse({'success': False, 'error': 'not_authenticated'})
    
    data = json.loads(request.body)
    cart = request.session.get('cart', {})
    
    if not cart:
        return JsonResponse({'success': False, 'error': 'empty_cart'})
    
    order = Order.objects.create(
        user=request.user,
        order_type=data.get('order_type', 'delivery'),
        address=data.get('address', ''),
        comment=data.get('comment', ''),
    )
    
    total = 0
    for item_id, qty in cart.items():
        try:
            mi = MenuItem.objects.get(id=int(item_id))
            OrderItem.objects.create(
                order=order,
                menu_item=mi,
                quantity=qty,
                price=mi.price,
            )
            total += int(mi.price) * qty
        except MenuItem.DoesNotExist:
            pass
    
    order.total_price = total
    order.save()

    # Telegramga bildirishnoma yuborish
    send_telegram_notification(order)

    request.session['cart'] = {}
    request.session.modified = True
    
    return JsonResponse({'success': True, 'order_id': order.id})


def get_orders(request):
    if not request.user.is_authenticated:
        return JsonResponse({'success': False, 'error': 'not_authenticated'})
    
    lang = request.session.get('lang', 'uz')
    orders = request.user.orders.all()[:20]
    data = []
    for order in orders:
        items = []
        for oi in order.items.all():
            items.append({
                'name': oi.menu_item.get_name(lang),
                'quantity': oi.quantity,
                'price': int(oi.price),
            })
        data.append({
            'id': order.id,
            'status': order.status,
            'total_price': int(order.total_price),
            'created_at': order.created_at.strftime('%d.%m.%Y %H:%M'),
            'items': items,
        })
    return JsonResponse({'orders': data})
