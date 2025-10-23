from django.urls import path
from . views import *


app_name = 'oscar'

urlpatterns = [
    path('home', home, name='home'),
    path('view/', view_employee, name='view_employee'),
    path('add/', add_employee, name='add_employee'),
    path('delete_employee/', delete_Employee, name='delete_employee'),
    path('delete/<int:id>/', delete, name='delete'),
    path('filter/', filter_employee, name='filter_employee'),

]

