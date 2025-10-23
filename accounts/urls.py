from django.urls import path
from . views import *
from django.contrib.auth import views as auth_views



urlpatterns = [
    path('', register, name='register'),
    path('accounts/login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout', logout, name='logout'),
]
