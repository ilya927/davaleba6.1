from ast import Dict, Tuple
from dataclasses import dataclass
from encodings.punycode import T
from pyexpat import model
from typing import Any
from django.shortcuts import render
from django.http import HttpResponse
from .models import Car
from django.db.models import Q,F
from django.http import JsonResponse
# Create your views here.

# @dataclass
# class SearchTerm:
#     model: str
#     make: str
    
#     model_year: Tuple[int,int]
    
#     price: Tuple[float, float]
#     year: Tuple[int, int]
#     stock: Tuple[int, int]
    
#     additional_filters: Dict[str, Any]

#წამოიღოს ყველა
def get_all(request):
    data = Car.objects.all()
    return HttpResponse(data)
#წამოიღოს კონკრეტული მანქანა ID-ით
def get_one(request, car_id):
    data1 = Car.objects.get(id=car_id) 
    return HttpResponse(data1)

#წამოიღოს კონკრეტლი მწარმოებელის მანქანები
#api/v1/cars/make/<make:str>/
def get_by_make(request, make):
    data2 = Car.objects.filter(make__iexact=make)
    return HttpResponse(data2)

#წამოიღოს მანქანები ფასის range-ში (წამოიღოს მხოლოდ მანქანის მოდელის და მწარმოებელი)
def get_by_price_range(request, min_price, max_price):
    data3 = Car.objects.filter(Q(price__gte=min_price) & Q(price__lte=max_price))
    return HttpResponse(data3)

#წამოიღოს მანქანების მოდელების სახელები (მხოლოდ სახელები ტუპლი არა) რაღაც ფასსზე ნაკლები
#ან (ფასი გაყოფილი 500) ზე stock ზე ნაკლები
def get_by_price_less_or_stock_less_then_price(request, price, stock):
        cars = Car.objects.filter(Q(price__lt=price) | Q(stock__lt=F('price') / 500))
        return HttpResponse(cars)

# #ეს მერე ვქნათ
# def get_by_make_or_model(request, search_term:SearchTerm):
#     pass