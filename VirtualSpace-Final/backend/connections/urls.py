from django.urls import path
from . import views

urlpatterns = [
    path('', views.my_connections, name='my-connections'),
    path('pending/', views.pending_requests, name='pending-requests'),
    path('suggestions/', views.suggestions, name='suggestions'),
    path('request/<int:user_id>/', views.send_request, name='send-request'),
    path('<int:pk>/respond/', views.respond_request, name='respond-request'),
]
