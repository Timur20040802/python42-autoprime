from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static
from diplom import views as diplom_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('diplom.urls')),  # ваше приложение
]

# Добавляем auth URLs стандартным способом
urlpatterns += [
    path('login/', auth_views.LoginView.as_view(template_name='diplom/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', diplom_views.register_view, name='register'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)