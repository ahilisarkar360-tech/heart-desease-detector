from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_page, name='login'),
    path('predict/', views.heart_form, name='heart_form'),
    path('logout/', views.logout_page, name='logout'),
]
