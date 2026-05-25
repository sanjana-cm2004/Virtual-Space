from django.urls import path
from . import views

urlpatterns = [
    path('', views.FeedView.as_view(), name='feed'),
    path('posts/', views.PostCreateView.as_view(), name='create-post'),
    path('posts/<int:pk>/', views.PostDetailView.as_view(), name='post-detail'),
    path('posts/<int:pk>/like/', views.toggle_like, name='toggle-post-like'),
    path('posts/<int:pk>/comments/', views.add_comment, name='post-comment'),
]
