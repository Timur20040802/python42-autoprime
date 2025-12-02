from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Car(models.Model):
    brand = models.CharField(max_length=100, verbose_name="Марка")
    model = models.CharField(max_length=100, verbose_name="Модель")
    year = models.PositiveIntegerField(verbose_name="Год")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена (₽)")  # Изменили здесь
    mileage = models.PositiveIntegerField(verbose_name="Пробег (км)")
    transmission = models.CharField(max_length=50, choices=[('manual', 'Механика'), ('auto', 'Автомат')], verbose_name="Трансмиссия")
    fuel = models.CharField(max_length=50, choices=[('diesel', 'Дизель'), ('petrol', 'Бензин'), ('electric', 'Электро')], verbose_name="Топливо")
    body_type = models.CharField(max_length=50, choices=[('sedan', 'Седан'), ('hatchback', 'Хэтчбек'), ('crossover', 'Кроссовер'), ('wagon', 'Универсал'), ('coupe', 'Купе')], verbose_name="Кузов")
    image = models.ImageField(upload_to='cars/', blank=True, null=True, verbose_name="Фото")
    is_new = models.BooleanField(default=False, verbose_name="Новый?")
    description = models.TextField(blank=True, verbose_name="Описание")
    
    # Новые поля для объявлений
    owner = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, verbose_name="Владелец")
    is_active = models.BooleanField(default=True, verbose_name="Активное объявление")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="Дата создания")
    views = models.PositiveIntegerField(default=0, verbose_name="Просмотры")
    likes = models.PositiveIntegerField(default=0, verbose_name="Лайки")

    def __str__(self):
        return f"{self.brand} {self.model} ({self.year})"

    class Meta:
        verbose_name = "Автомобиль"
        verbose_name_plural = "Автомобили"

class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    car = models.ForeignKey(Car, on_delete=models.CASCADE, verbose_name="Автомобиль")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата добавления")

    class Meta:
        verbose_name = "Избранное"
        verbose_name_plural = "Избранные"
        unique_together = ['user', 'car']

    def __str__(self):
        return f"{self.user.username} - {self.car.brand} {self.car.model}"