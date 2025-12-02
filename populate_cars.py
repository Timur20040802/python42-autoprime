import os
import django
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'metanit.settings')
django.setup()

from diplom.models import Car

def populate_cars():
    cars_data = [
    {
        'brand': 'Toyota',
        'model': 'Camry', 
        'year': 2019,
        'price': 25000 * 90,  # 2,250,000 ₽
        'mileage': 40000,
        'transmission': 'auto',
        'fuel': 'petrol',
        'body_type': 'sedan',
        'description': 'Toyota Camry 2019 года в отличном состоянии'
    },
    {
        'brand': 'Honda',
        'model': 'CR-V',
        'year': 2020, 
        'price': 28000 * 90,  # 2,520,000 ₽
        'mileage': 29000,
        'transmission': 'auto',
        'fuel': 'petrol',
        'body_type': 'crossover',
        'description': 'Honda CR-V 2020, полный привод'
    },
    {
        'brand': 'Ford',
        'model': 'F-150',
        'year': 2018,
        'price': 35000 * 90,  # 3,150,000 ₽
        'mileage': 72000,
        'transmission': 'auto', 
        'fuel': 'petrol',
        'body_type': 'crossover',
        'description': 'Ford F-150 2018, мощный пикап'
    },
    {
        'brand': 'BMW',
        'model': 'X3',
        'year': 2021,
        'price': 45000 * 90,  # 4,050,000 ₽
        'mileage': 19000,
        'transmission': 'auto',
        'fuel': 'petrol', 
        'body_type': 'crossover',
        'description': 'BMW X3 2021, премиальный кроссовер'
    },
    {
        'brand': 'Mercedes-Benz',
        'model': 'C-Class',
        'year': 2020,
        'price': 42000 * 90,  # 3,780,000 ₽
        'mileage': 24000,
        'transmission': 'auto',
        'fuel': 'petrol',
        'body_type': 'sedan',
        'description': 'Mercedes C-Class 2020, бизнес-класс'
    },
    {
        'brand': 'Honda', 
        'model': 'Civic',
        'year': 2017,
        'price': 18000 * 90,  # 1,620,000 ₽
        'mileage': 56000,
        'transmission': 'manual',
        'fuel': 'petrol',
        'body_type': 'sedan',
        'description': 'Honda Civic 2017, экономичный седан'
    }
]
    Car.objects.all().delete()
    for car_data in cars_data:
        Car.objects.create(**car_data)
        print(f"Добавлен: {car_data['brand']} {car_data['model']} {car_data['year']}")

    print("✅ База успешно заполнена!")

if __name__ == '__main__':
    populate_cars()