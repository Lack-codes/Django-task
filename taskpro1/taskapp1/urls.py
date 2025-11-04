from django.urls import path
from .views import *

urlpatterns = [
    path('reg/',register_from, name='reg'),
    path('show/',show_details, name='show'),
]
