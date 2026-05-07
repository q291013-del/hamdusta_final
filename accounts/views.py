import uuid
import json
from django.shortcuts import redirect
from django.http import JsonResponse
from django.contrib.auth import login, logout
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from .models import CustomUser


@csrf_exempt
@require_POST
def register(request):
    """Foydalanuvchi ism va familya bilan ro'yxatdan o'tadi va sessiyaga kiradi."""
    data = json.loads(request.body)
    first_name = data.get('first_name', '').strip()
    last_name = data.get('last_name', '').strip()

    if not first_name:
        return JsonResponse({'success': False, 'error': 'Ism kiritilmadi'})
    if not last_name:
        return JsonResponse({'success': False, 'error': 'Familya kiritilmadi'})

    # Agar foydalanuvchi allaqachon kirgan bo'lsa, ma'lumotlarini yangilaymiz
    if request.user.is_authenticated:
        user = request.user
        user.first_name = first_name
        user.last_name = last_name
        user.save()
    else:
        # Yangi noyob telefon raqam (placeholder) bilan user yaratamiz
        fake_phone = 'guest_' + uuid.uuid4().hex[:12]
        user = CustomUser.objects.create_user(phone=fake_phone)
        user.first_name = first_name
        user.last_name = last_name
        user.is_verified = True
        user.save()
        login(request, user, backend='django.contrib.auth.backends.ModelBackend')

    return JsonResponse({
        'success': True,
        'user': {
            'first_name': user.first_name,
            'last_name': user.last_name,
            'phone': user.phone,
        }
    })


def logout_view(request):
    logout(request)
    return redirect('/')


def get_user_info(request):
    if request.user.is_authenticated:
        return JsonResponse({
            'authenticated': True,
            'phone': request.user.phone,
            'first_name': request.user.first_name,
            'last_name': request.user.last_name,
        })
    return JsonResponse({'authenticated': False})
