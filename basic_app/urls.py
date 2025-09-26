from django.urls import path
from basic_app import views

# Template URLs!
# app name variable
app_name = 'basic_app'

urlpatterns = [
    path('register/', views.register, name='register'),
    path('', views.index, name='index'),   # matches /basic_app/ if included at 'basic_app/',
    path('user_login/', views.user_login, name='user_login'),
    path('user_logout/', views.user_logout, name='user_logout')
    
]