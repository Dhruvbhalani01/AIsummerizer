from django.contrib import admin
from django.urls import path
from . import views   # or from summarizer import views (if inside app)

urlpatterns = [
    path('register/', views.register, name='register'),
    path('', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('reset_password/', views.reset_password, name='reset_password'),
    path('summarizer/', views.summarizer_view, name='summarizer'),    
]