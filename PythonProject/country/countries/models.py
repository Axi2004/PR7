from django.db import models


class Country(models.Model):
    CONTINENT_CHOICES = [
        ('AS', 'Азия'),
        ('EU', 'Европа'),
        ('NA', 'Северная Америка'),
        ('SA', 'Южная Америка'),
        ('AF', 'Африка'),
        ('OC', 'Океания'),
        ('AN', 'Антарктида'),
    ]

    name = models.CharField(max_length=100, verbose_name='Название страны')
    capital = models.CharField(max_length=100, verbose_name='Столица')
    continent = models.CharField(max_length=2, choices=CONTINENT_CHOICES, verbose_name='Континент')
    population = models.PositiveBigIntegerField(verbose_name='Население')
    area = models.FloatField(verbose_name='Площадь (км²)')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Страна'
        verbose_name_plural = 'Страны'
        ordering = ['name']