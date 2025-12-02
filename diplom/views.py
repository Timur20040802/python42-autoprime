from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.core.paginator import Paginator
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import AuthenticationForm
import random
from .models import Car, Favorite
from .forms import ContactForm, FinanceForm, CustomUserCreationForm, CarAdForm

def get_car_images(brand, model):
    """Возвращает список красивых фото для автомобиля"""
    car_images_dict = {
        'Toyota Camry': [
            'https://images.unsplash.com/photo-1621007947382-bb3c3994e3fb?ixlib=rb-4.0.3&auto=format&fit=crop&w=1350&q=80',
            'https://images.unsplash.com/photo-1580274437635-5c2490e5c71a?ixlib=rb-4.0.3&auto=format&fit=crop&w=1350&q=80',
        ],
        'Honda CR-V': [
            'https://images.unsplash.com/photo-1603584173870-7f23fdae1b7a?ixlib=rb-4.0.3&auto=format&fit=crop&w=1350&q=80',
        ],
        'Ford F-150': [
            'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?ixlib=rb-4.0.3&auto=format&fit=crop&w=1350&q=80',
        ],
        'BMW X3': [
            'https://images.unsplash.com/photo-1555215695-3004980ad54e?ixlib=rb-4.0.3&auto=format&fit=crop&w=1350&q=80',
        ],
        'Mercedes C-Class': [
            'https://images.unsplash.com/photo-1563720223485-8d84e6e34d0a?ixlib=rb-4.0.3&auto=format&fit=crop&w=1350&q=80',
        ],
        'Honda Civic': [
            'https://images.unsplash.com/photo-1544636331-e26879cd4d9b?ixlib=rb-4.0.3&auto=format&fit=crop&w=1350&q=80',
        ]
    }
    
    key = f"{brand} {model}"
    return car_images_dict.get(key, ['https://images.unsplash.com/photo-1544636331-e26879cd4d9b?ixlib=rb-4.0.3&auto=format&fit=crop&w=1350&q=80'])

def home(request):
    # Показываем только активные объявления
    cars = Car.objects.filter(is_active=True).order_by('-created_at')
    
    # Обработка поиска и фильтров из GET параметров
    brand_filter = request.GET.get('brand')
    model_filter = request.GET.get('model')
    price_filter = request.GET.get('price')
    
    if brand_filter and brand_filter != 'Любая':
        cars = cars.filter(brand__icontains=brand_filter)
    if model_filter and model_filter != 'Любая':
        cars = cars.filter(model__icontains=model_filter)
    if price_filter:
        try:
            cars = cars.filter(price__lte=float(price_filter))
        except ValueError:
            pass
    
    # Добавляем красивые фото и информацию об избранном
    for car in cars:
        # Если у автомобиля есть свое фото - используем его
        if car.image:
            car.display_image = car.image.url
            car.display_images = [car.image.url]
        else:
            # Иначе используем стандартные фото
            images = get_car_images(car.brand, car.model)
            car.display_images = images
            car.display_image = random.choice(images) if images else images[0]
        
        # Проверяем, добавлен ли автомобиль в избранное текущим пользователем
        if request.user.is_authenticated:
            car.is_favorite = Favorite.objects.filter(user=request.user, car=car).exists()
        else:
            car.is_favorite = False
    
    paginator = Paginator(cars, 8)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # Обработка AJAX запросов для форм
    if request.headers.get('x-requested-with') == 'XMLHttpRequest' and request.method == 'POST':
        if 'contact' in request.POST:
            form = ContactForm(request.POST)
            if form.is_valid():
                return JsonResponse({'success': True})
            return JsonResponse({'errors': form.errors}, status=400)
        elif 'finance' in request.POST:
            form = FinanceForm(request.POST)
            if form.is_valid():
                price = form.cleaned_data['price']
                down = form.cleaned_data.get('down', 0)
                months = form.cleaned_data['months']
                apr = form.cleaned_data.get('apr', 5) / 100 / 12
                
                loan = price - down
                if apr > 0 and months > 0:
                    payment = loan * (apr * (1 + apr)**months) / ((1 + apr)**months - 1)
                else:
                    payment = loan / months if months > 0 else 0
                    
                return JsonResponse({'payment': round(payment, 2)})
            return JsonResponse({'errors': form.errors}, status=400)

    context = {
        'page_obj': page_obj,
        'cars': page_obj.object_list,
    }
    return render(request, 'diplom/index.html', context)

def car_detail(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    # Увеличиваем счетчик просмотров
    car.views += 1
    car.save()
    
    # Добавляем фото для отображения
    if car.image:
        car.display_image = car.image.url
        car.display_images = [car.image.url]
    else:
        images = get_car_images(car.brand, car.model)
        car.display_images = images
        car.display_image = images[0] if images else None
    
    # Проверяем, добавлен ли автомобиль в избранное
    if request.user.is_authenticated:
        car.is_favorite = Favorite.objects.filter(user=request.user, car=car).exists()
    else:
        car.is_favorite = False
    
    return render(request, 'diplom/car_detail.html', {'car': car})

def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Регистрация прошла успешно! Добро пожаловать!')
            return redirect('cars:home')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'diplom/register.html', {'form': form})

# ФУНКЦИИ ДЛЯ ОБЪЯВЛЕНИЙ

@login_required
def create_ad(request):
    """Создание нового объявления"""
    if request.method == 'POST':
        form = CarAdForm(request.POST, request.FILES)
        if form.is_valid():
            car = form.save(commit=False)
            car.owner = request.user
            car.save()
            messages.success(request, 'Объявление успешно создано!')
            return redirect('cars:my_ads')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
    else:
        form = CarAdForm()
    
    return render(request, 'diplom/create_ad.html', {'form': form})

@login_required
def my_ads(request):
    """Мои объявления"""
    cars = Car.objects.filter(owner=request.user).order_by('-created_at')
    
    # Добавляем фото для отображения
    for car in cars:
        if car.image:
            car.display_image = car.image.url
        else:
            images = get_car_images(car.brand, car.model)
            car.display_image = random.choice(images) if images else images[0]
    
    return render(request, 'diplom/my_ads.html', {'cars': cars})

@login_required
def edit_ad(request, car_id):
    """Редактирование объявления"""
    car = get_object_or_404(Car, id=car_id, owner=request.user)
    
    if request.method == 'POST':
        form = CarAdForm(request.POST, request.FILES, instance=car)
        if form.is_valid():
            form.save()
            messages.success(request, 'Объявление успешно обновлено!')
            return redirect('cars:my_ads')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
    else:
        form = CarAdForm(instance=car)
    
    return render(request, 'diplom/edit_ad.html', {'form': form, 'car': car})

@login_required
def delete_ad(request, car_id):
    """Удаление объявления"""
    car = get_object_or_404(Car, id=car_id, owner=request.user)
    
    if request.method == 'POST':
        car.delete()
        messages.success(request, 'Объявление успешно удалено!')
        return redirect('cars:my_ads')
    
    return render(request, 'diplom/delete_ad.html', {'car': car})

@login_required
def toggle_ad(request, car_id):
    """Активация/деактивация объявления"""
    car = get_object_or_404(Car, id=car_id, owner=request.user)
    car.is_active = not car.is_active
    car.save()
    
    status = "активно" if car.is_active else "неактивно"
    messages.success(request, f'Объявление теперь {status}')
    return redirect('cars:my_ads')

# НОВЫЕ ФУНКЦИИ ДЛЯ ИЗБРАННОГО

@login_required
def toggle_favorite(request, car_id):
    """Добавление/удаление автомобиля из избранного"""
    car = get_object_or_404(Car, id=car_id)
    
    # Проверяем, есть ли уже в избранном
    favorite, created = Favorite.objects.get_or_create(user=request.user, car=car)
    
    if not created:
        # Если уже было в избранном - удаляем
        favorite.delete()
        car.likes = max(0, car.likes - 1)  # Уменьшаем счетчик лайков
        car.save()
        message = 'Автомобиль удален из избранного'
        is_favorite = False
    else:
        # Если добавили в избранное
        car.likes += 1  # Увеличиваем счетчик лайков
        car.save()
        message = 'Автомобиль добавлен в избранное'
        is_favorite = True
    
    # Для AJAX запросов возвращаем JSON
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'message': message,
            'is_favorite': is_favorite,
            'likes_count': car.likes
        })
    
    messages.success(request, message)
    return redirect(request.META.get('HTTP_REFERER', 'cars:home'))

@login_required
def favorites(request):
    """Страница избранных автомобилей"""
    favorite_cars = Car.objects.filter(
        favorite__user=request.user
    ).order_by('-favorite__created_at')
    
    # Добавляем фото для отображения
    for car in favorite_cars:
        if car.image:
            car.display_image = car.image.url
            car.display_images = [car.image.url]
        else:
            images = get_car_images(car.brand, car.model)
            car.display_images = images
            car.display_image = random.choice(images) if images else images[0]
        
        car.is_favorite = True  # Все автомобили на этой странице в избранном
    
    return render(request, 'diplom/favorites.html', {'cars': favorite_cars})