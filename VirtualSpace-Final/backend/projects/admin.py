from django.contrib import admin
from .models import Project, ProjectTag, ProjectLike, Comment
admin.site.register(Project)
admin.site.register(ProjectTag)
admin.site.register(ProjectLike)
admin.site.register(Comment)
