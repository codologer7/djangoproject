from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),   
    path('contact/', views.contact, name='contact'),  
    path('add/', views.add_member, name='add_member'),
    path('detail/<int:id>/', views.member_detail, name='member_detail'),
    path('edit/<int:id>/', views.edit_member, name='edit_member'),
    path('delete/<int:id>/', views.delete_member, name='delete_member'),
]