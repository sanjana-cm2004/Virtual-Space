from django.urls import path
from . import views

urlpatterns = [
    path('', views.ProjectListCreateView.as_view(), name='projects'),
    path('mine/', views.MyProjectsView.as_view(), name='my-projects'),
    path('<int:pk>/', views.ProjectDetailView.as_view(), name='project-detail'),
    path('<int:pk>/like/', views.toggle_like, name='toggle-like'),
    path('<int:pk>/comments/', views.add_comment, name='add-comment'),
]
