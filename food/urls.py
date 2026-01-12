from django.urls import path
from .views import food_index

app_name = 'food'

urlpatterns = [
    path('', food_index, name='index'),
]
