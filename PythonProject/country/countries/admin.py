from django.contrib import admin
from .models import Country


@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ('name', 'capital', 'continent', 'population', 'area')
    list_filter = ('continent',)
    search_fields = ('name', 'capital')
    ordering = ('name',)


# Команда для создания тестовых данных (management/commands/populate_countries.py)
"""
from django.core.management.base import BaseCommand
from countries.models import Country

class Command(BaseCommand):
    help = 'Populate database with sample countries'

    def handle(self, *args, **options):
        countries_data = [
            {'name': 'Россия', 'capital': 'Москва', 'continent': 'EU', 'population': 146000000, 'area': 17100000},
            {'name': 'США', 'capital': 'Вашингтон', 'continent': 'NA', 'population': 331000000, 'area': 9830000},
            {'name': 'Китай', 'capital': 'Пекин', 'continent': 'AS', 'population': 1400000000, 'area': 9600000},
            {'name': 'Бразилия', 'capital': 'Бразилиа', 'continent': 'SA', 'population': 213000000, 'area': 8510000},
            {'name': 'Германия', 'capital': 'Берлин', 'continent': 'EU', 'population': 83000000, 'area': 357000},
            {'name': 'Япония', 'capital': 'Токио', 'continent': 'AS', 'population': 126000000, 'area': 377000},
            {'name': 'Египет', 'capital': 'Каир', 'continent': 'AF', 'population': 104000000, 'area': 1000000},
            {'name': 'Австралия', 'capital': 'Канберра', 'continent': 'OC', 'population': 25600000, 'area': 7690000},
        ]

        for data in countries_data:
            Country.objects.get_or_create(**data)

        self.stdout.write(self.style.SUCCESS('Successfully populated countries'))
"""