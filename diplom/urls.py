from django.urls import path
from . import views

app_name = 'cars'

urlpatterns = [
    path('', views.home, name='home'),
    path('car/<int:car_id>/', views.car_detail, name='car_detail'),
    path('register/', views.register_view, name='register'),
    
    # URL для объявлений
    path('create-ad/', views.create_ad, name='create_ad'),
    path('my-ads/', views.my_ads, name='my_ads'),
    path('edit-ad/<int:car_id>/', views.edit_ad, name='edit_ad'),
    path('delete-ad/<int:car_id>/', views.delete_ad, name='delete_ad'),
    path('toggle-ad/<int:car_id>/', views.toggle_ad, name='toggle_ad'),
    
    # Новые URL для избранного
    path('favorites/', views.favorites, name='favorites'),
    path('toggle-favorite/<int:car_id>/', views.toggle_favorite, name='toggle_favorite'),
]