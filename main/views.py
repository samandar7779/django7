from django.shortcuts import render
from django.http import HttpResponse, HttpRequest

from .models import Brand, Car


def home(request):
    brands = Brand.objects.all()
    cars = Car.objects.all()
    context = {
        'brands': brands,
        'cars': cars,
        'title': "Kitoblar olami"
    }
    return render(request, 'main/index.html', context)


def car_detail(request, car_id):
    car = Car.objects.get(id=car_id)
    brands = Brand.objects.all()
    context = {
        'car': car,
        'brands': brands
    }
    return render(request, 'main/detail.html', context)


def car_by_brand(request, brand_id):
    brands = Brand.objects.all()
    brand = Brand.objects.get(id=brand_id)
    cars = Car.objects.filter(brand=brand)

    context = {
        'brands': brands,
        'cars': cars,
        'title': brand.name
    }
    return render(request, 'main/index.html', context)

def add_book(request: HttpRequest):
    print(request.GET)
    return render(request, 'main/add_book.html')
