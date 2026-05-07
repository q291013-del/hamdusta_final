import json
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.db.models import Q
from .models import Category, MenuItem


def index(request):
    lang = request.session.get('lang', 'uz')
    categories = Category.objects.filter(is_active=True)
    return render(request, 'index.html', {'categories': categories, 'lang': lang})


def set_language(request, lang):
    if lang in ['uz', 'ru', 'en']:
        request.session['lang'] = lang
    return JsonResponse({'success': True, 'lang': lang})


def get_menu(request):
    lang = request.session.get('lang', 'uz')
    category_id = request.GET.get('category')
    sort = request.GET.get('sort', '')

    items = MenuItem.objects.filter(is_active=True)

    if category_id:
        items = items.filter(category_id=category_id)

    if sort == 'az':
        items = items.order_by(f'name_{lang}')
    elif sort == 'za':
        items = items.order_by(f'-name_{lang}')
    elif sort == 'price_asc':
        items = items.order_by('price')
    elif sort == 'price_desc':
        items = items.order_by('-price')
    elif sort == 'rating':
        items = items.order_by('-rating')

    data = []
    for item in items:
        data.append({
            'id': item.id,
            'name': item.get_name(lang),
            'description': item.get_description(lang),
            'ingredients': item.get_ingredients(lang),
            'price': int(item.price),
            'price_formatted': item.price_formatted,
            'weight': item.weight,
            'image': item.image.url if item.image else '/static/img/no-food.png',
            'is_available': item.is_available,
            'rating': float(item.rating),
            'reviews_count': item.reviews_count,
            'category_id': item.category_id,
        })
    return JsonResponse({'items': data})


def get_categories(request):
    lang = request.session.get('lang', 'uz')
    categories = Category.objects.filter(is_active=True)
    data = []
    for cat in categories:
        data.append({
            'id': cat.id,
            'name': cat.get_name(lang),
            'image': cat.image.url if cat.image else '',
        })
    return JsonResponse({'categories': data})


def get_item(request, item_id):
    lang = request.session.get('lang', 'uz')
    item = get_object_or_404(MenuItem, id=item_id, is_active=True)
    return JsonResponse({
        'id': item.id,
        'name': item.get_name(lang),
        'description': item.get_description(lang),
        'ingredients': item.get_ingredients(lang),
        'price': int(item.price),
        'price_formatted': item.price_formatted,
        'weight': item.weight,
        'image': item.image.url if item.image else '/static/img/no-food.png',
        'is_available': item.is_available,
        'rating': float(item.rating),
        'reviews_count': item.reviews_count,
    })
