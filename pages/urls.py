from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('riads/', views.riads, name='riads'),
    path('restaurants/', views.restaurants, name='restaurants'),
    path('hotels/', views.hotels, name='hotels'),
    path('bouquets/', views.bouquets, name='bouquets'),
    path('bouquets/<slug:slug>/', views.bouquet_detail, name='bouquet_detail'),
]
