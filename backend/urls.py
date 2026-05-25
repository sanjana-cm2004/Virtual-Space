from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('admin/', admin.site.urls),

    # Frontend pages — served by Django
    path('', TemplateView.as_view(template_name='index.html'), name='home'),
    path('dashboard/', TemplateView.as_view(template_name='dashboard.html'), name='dashboard'),
    path('profile/', TemplateView.as_view(template_name='profile.html'), name='profile'),
    path('projects/', TemplateView.as_view(template_name='projects.html'), name='projects'),
    path('courses/', TemplateView.as_view(template_name='courses.html'), name='courses'),
    path('jobs/', TemplateView.as_view(template_name='jobs.html'), name='jobs'),
    path('connections/', TemplateView.as_view(template_name='connections.html'), name='connections'),
    path('reset-password/', TemplateView.as_view(template_name='reset_password.html'), name='reset-password'),
    path('profile/', TemplateView.as_view(template_name='profile.html'), name='profile'),

    # Auth API
    path('api/auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # App APIs
    path('api/users/', include('users.urls')),
    path('api/projects/', include('projects.urls')),
    path('api/courses/', include('courses.urls')),
    path('api/connections/', include('connections.urls')),
    path('api/jobs/', include('jobs.urls')),
    path('api/feed/', include('feed.urls')),

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
