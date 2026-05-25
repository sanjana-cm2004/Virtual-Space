from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Profile, Skill, UserSkill, Notification

admin.site.register(User, UserAdmin)
admin.site.register(Profile)
admin.site.register(Skill)
admin.site.register(UserSkill)
admin.site.register(Notification)
