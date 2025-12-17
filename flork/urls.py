from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.permissions import IsAdminUser, AllowAny
from django.contrib.auth.decorators import user_passes_test


admin_required = user_passes_test(lambda u: u.is_staff, login_url='/404/')



urlpatterns = [
    path(
        "super-schema-9sdh29/",
        admin_required(SpectacularAPIView.as_view()),
        name="schema"
    ),
    path(
        "super-docs-9sdh29/",
        admin_required(SpectacularSwaggerView.as_view(url_name="schema")),
        name="swagger"
    ),


    path('admin/', admin.site.urls),
#    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
#    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('accounts/', include('accounts.urls', namespace='accounts')),
    path('blogs/', include('blogs.urls', namespace='blogs')),
    path('team/', include('team.urls', namespace='team')),
    path('contact/', include('contact.urls', namespace='contact')),
    path('about/', include('about.urls', namespace='about'))
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


