from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.permissions import IsAdminUser


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/schema/', SpectacularAPIView.as_view(permission_classes=[IsAdminUser]), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema', permission_classes=[IsAdminUser]), name='swagger-ui'),
    path('accounts/', include('accounts.urls', namespace='accounts')),
    path('blogs/', include('blogs.urls', namespace='blogs')),
    path('team/', include('team.urls', namespace='team')),
    path('contact/', include('contact.urls', namespace='contact')),
    path('about/', include('about.urls', namespace='about'))
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


