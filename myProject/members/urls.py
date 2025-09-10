from . import views
from django.urls import path

urlpatterns = [
    path('', views.index, name = 'index'),
    path('signup/', views.signup, name = 'signup'),
    path('login/', views.loginPage, name = 'login'),
    path('home/', views.home, name='home'),
    path('about/', views.about, name = 'about'),
    path('contact/', views.contact, name = 'contact'),
    path('logout/', views.logout, name='logout'),
]