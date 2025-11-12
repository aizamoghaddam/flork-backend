from django.urls import path
from rest_framework.urls import app_name
from . import views


app_name = 'accounts'
urlpatterns = [
    path('register/', views.UserRegister.as_view(), name = 'register'),
    path('login/', views.UserLogin.as_view(), name='login'),
    path('profile/', views.UserProfileView.as_view(), name='update_get_profile')
]

