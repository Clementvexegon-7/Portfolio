
from django.contrib import admin
from django.urls import path
from folioapp import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.home, name='index'),

    path('portfolio/', views.portfolio, name='portfolio_details'),
    path('service/', views.service, name='service_details'),
    path('starter/', views.starter, name='starter'),
    path('contact/', views.contact, name='contact'),
]