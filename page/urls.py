from django.urls import path
from .views import list_phone

urlpatterns=[
    path("",list_phone,name='list'),

]