from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('api/menu/', views.get_menu, name='get_menu'),
    path('api/categories/', views.get_categories, name='get_categories'),
    path('api/item/<int:item_id>/', views.get_item, name='get_item'),
    path('api/set-language/<str:lang>/', views.set_language, name='set_language'),
]
