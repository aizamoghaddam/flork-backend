from django.urls import path
from rest_framework.urls import app_name
from . import views
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

app_name = 'accounts'
urlpatterns = [
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('register/', views.UserRegister.as_view(), name = 'register'),
    path('login/', views.UserLogin.as_view(), name='login'),
    path('profile/', views.UserProfileView.as_view(), name='update_get_profile')
]

