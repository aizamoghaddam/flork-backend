from django.urls import path
from.views import AboutCLView, AboutRView

app_name = 'about'
urlpatterns = [
    path('about/', AboutCLView.as_view(), name='aboutCL'),
    path('about/<str:title>/', AboutRView.as_view(), name='aboutR')
]