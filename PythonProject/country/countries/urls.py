from django.urls import path
from . import views  # Импорт views из текущего приложения

app_name = 'countries'

urlpatterns = [
    path('', views.country_list, name='country_list'),
    path('advanced-search/', views.advanced_search, name='advanced_search'),
]