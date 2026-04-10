from django.urls import path
from .views import get_products,get_product,create_order,register,login

urlpatterns = [

    path('register/',register, name='register'),  # for traditional frontend
    path('login/',login, name='login'),
    path('products/',get_products),
    path('products/<int:id>/',get_product),
    path('create-order/', create_order),
     
]