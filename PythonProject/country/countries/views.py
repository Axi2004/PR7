from django.shortcuts import render
from django.db.models import Q
from .models import Country
from .forms import SimpleSearchForm, AdvancedSearchForm


def country_list(request):
    """
    Главная страница со списком стран и простым поиском
    """
    countries = Country.objects.all()
    form = SimpleSearchForm(request.GET or None)

    if form.is_valid():
        query = form.cleaned_data['query']
        if query:
            countries = countries.filter(
                Q(name__icontains=query) |
                Q(capital__icontains=query) |
                Q(continent__icontains=query)
            )

    context = {
        'countries': countries,
        'form': form,
        'total_countries': countries.count()
    }
    return render(request, 'countries/country_list.html', context)


def advanced_search(request):
    """
    Страница расширенного поиска
    """
    countries = Country.objects.all()
    form = AdvancedSearchForm(request.GET or None)

    if form.is_valid():
        name = form.cleaned_data['name']
        capital = form.cleaned_data['capital']
        continent = form.cleaned_data['continent']
        population_min = form.cleaned_data['population_min']
        population_max = form.cleaned_data['population_max']
        area_min = form.cleaned_data['area_min']
        area_max = form.cleaned_data['area_max']

        if name:
            countries = countries.filter(name__icontains=name)
        if capital:
            countries = countries.filter(capital__icontains=capital)
        if continent:
            countries = countries.filter(continent=continent)
        if population_min:
            countries = countries.filter(population__gte=population_min)
        if population_max:
            countries = countries.filter(population__lte=population_max)
        if area_min:
            countries = countries.filter(area__gte=area_min)
        if area_max:
            countries = countries.filter(area__lte=area_max)

    context = {
        'countries': countries,
        'form': form,
        'total_countries': countries.count()
    }
    return render(request, 'countries/advanced_search.html', context)