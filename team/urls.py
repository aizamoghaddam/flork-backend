from django.urls import path
from .views import *

app_name = 'team'
urlpatterns = [
    path('team/', TeamView.as_view(), name='team')
]