from django.urls import path
from . import views

urlpatterns = [
    path('', views.JobListCreateView.as_view(), name='jobs'),
    path('<int:pk>/', views.JobDetailView.as_view(), name='job-detail'),
    path('<int:pk>/apply/', views.apply_job, name='apply-job'),
    path('me/applications/', views.my_applications, name='my-applications'),
    path('applications/<int:app_id>/status/', views.update_application_status, name='update-status'),
]
