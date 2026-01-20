from django.contrib import admin
from django.urls import path
from seguros import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('novo-cliente/', views.inserir_cliente, name='add_cliente'),
    path('buscar/', views.buscar_seguro, name='buscar'),
]