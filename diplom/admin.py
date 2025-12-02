from django.contrib import admin
from .models import Car

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ['brand', 'model', 'year', 'price', 'is_new']
    list_filter = ['brand', 'year', 'is_new', 'fuel']
    search_fields = ['brand', 'model']
    ordering = ['-year']
