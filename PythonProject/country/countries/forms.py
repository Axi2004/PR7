from django import forms
from .models import Country


class SimpleSearchForm(forms.Form):
    """Форма для простого поиска"""
    query = forms.CharField(
        max_length=100,
        required=False,
        label='Поиск',
        widget=forms.TextInput(attrs={
            'placeholder': 'Поиск по названию, столице или континенту...',
            'class': 'uk-input'
        })
    )


class AdvancedSearchForm(forms.Form):
    """Форма для расширенного поиска"""
    name = forms.CharField(
        max_length=100,
        required=False,
        label='Название страны',
        widget=forms.TextInput(attrs={'class': 'uk-input'})
    )

    capital = forms.CharField(
        max_length=100,
        required=False,
        label='Столица',
        widget=forms.TextInput(attrs={'class': 'uk-input'})
    )

    continent = forms.ChoiceField(
        choices=[('', 'Все континенты')] + Country.CONTINENT_CHOICES,
        required=False,
        label='Континент',
        widget=forms.Select(attrs={'class': 'uk-select'})
    )

    population_min = forms.IntegerField(
        required=False,
        label='Население от',
        min_value=0,
        widget=forms.NumberInput(attrs={'class': 'uk-input', 'placeholder': '0'})
    )

    population_max = forms.IntegerField(
        required=False,
        label='до',
        min_value=0,
        widget=forms.NumberInput(attrs={'class': 'uk-input', 'placeholder': 'макс.'})
    )

    area_min = forms.FloatField(
        required=False,
        label='Площадь от (км²)',
        min_value=0,
        widget=forms.NumberInput(attrs={'class': 'uk-input', 'placeholder': '0'})
    )

    area_max = forms.FloatField(
        required=False,
        label='до (км²)',
        min_value=0,
        widget=forms.NumberInput(attrs={'class': 'uk-input', 'placeholder': 'макс.'})
    )