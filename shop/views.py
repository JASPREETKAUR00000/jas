from django.shortcuts import render


# Create your views here.
def index(response):
    return render(response, 'index.html')


def products(response):
    return render(response, 'products.html')
