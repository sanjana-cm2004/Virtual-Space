from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.RegisterView.as_view(), name='register'),
    path('logout/', views.logout, name='logout'),
    path('search/', views.search_users, name='search-users'),
    path('<int:pk>/', views.UserDetailView.as_view(), name='user-detail'),
    path('me/profile/', views.MyProfileView.as_view(), name='my-profile'),
    path('me/skills/', views.add_user_skill, name='add-skill'),
    path('me/skills/<int:skill_id>/', views.remove_user_skill, name='remove-skill'),
    path('<int:user_id>/endorse/<int:skill_id>/', views.endorse_skill, name='endorse-skill'),
    path('skills/', views.SkillListView.as_view(), name='skills'),
    path('notifications/', views.my_notifications, name='notifications'),
    path('notifications/read/', views.mark_all_read, name='mark-read'),
    path('forgot-password/', views.forgot_password, name='forgot-password'),
    path('reset-password/', views.reset_password, name='reset-password'),
]
