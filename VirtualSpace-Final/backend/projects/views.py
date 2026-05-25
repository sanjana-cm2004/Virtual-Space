from rest_framework import generics, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .models import Project, ProjectLike, Comment
from .serializers import ProjectSerializer, CommentSerializer
from users.models import Notification


class ProjectListCreateView(generics.ListCreateAPIView):
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Project.objects.filter(is_public=True).select_related('user')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class ProjectDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_context(self):
        return {'request': self.request}


class MyProjectsView(generics.ListAPIView):
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Project.objects.filter(user=self.request.user)


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def toggle_like(request, pk):
    project = Project.objects.get(pk=pk)
    like, created = ProjectLike.objects.get_or_create(project=project, user=request.user)
    if not created:
        like.delete()
        return Response({'liked': False, 'like_count': project.likes.count()})
    if project.user != request.user:
        Notification.objects.create(
            user=project.user,
            type='project_like',
            message=f"{request.user.username} liked your project '{project.title}'",
            entity_id=project.id
        )
    return Response({'liked': True, 'like_count': project.likes.count()})


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def add_comment(request, pk):
    project = Project.objects.get(pk=pk)
    serializer = CommentSerializer(data=request.data)
    if serializer.is_valid():
        comment = serializer.save(user=request.user, project=project)
        if project.user != request.user:
            Notification.objects.create(
                user=project.user,
                type='project_comment',
                message=f"{request.user.username} commented on '{project.title}'",
                entity_id=project.id
            )
        return Response(CommentSerializer(comment).data, status=201)
    return Response(serializer.errors, status=400)
