from django.contrib import admin
from .models import Category, MenuItem


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name_uz', 'name_ru', 'name_en', 'order', 'is_active']
    list_editable = ['order', 'is_active']


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ['name_uz', 'category', 'price', 'weight', 'is_available', 'is_active', 'rating']
    list_editable = ['price', 'is_available', 'is_active']
    list_filter = ['category', 'is_available', 'is_active']
    search_fields = ['name_uz', 'name_ru', 'name_en']
