# from django.shortcuts import render
# from .models import Restaurant
#
# def index(request):
#     restaurants = Restaurant.objects.all()
#     return render(request, 'food/index.html', {'restaurants': restaurants})
from django.shortcuts import render

def food_index(request):
    return render(request, 'food/index.html')
