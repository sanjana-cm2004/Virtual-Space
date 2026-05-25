from django.urls import path
from . import views

urlpatterns = [
    path('', views.CourseListCreateView.as_view(), name='courses'),
    path('<int:pk>/', views.CourseDetailView.as_view(), name='course-detail'),
    path('<int:pk>/enroll/', views.enroll, name='enroll'),
    path('me/enrolled/', views.my_enrollments, name='my-enrollments'),
    path('lessons/<int:lesson_id>/complete/', views.complete_lesson, name='complete-lesson'),
]
