from rest_framework import generics, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .models import JobPost, JobApplication
from .serializers import JobPostSerializer, JobApplicationSerializer
from users.models import Notification


class JobListCreateView(generics.ListCreateAPIView):
    serializer_class = JobPostSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        qs = JobPost.objects.filter(is_active=True)
        job_type = self.request.GET.get('type')
        is_remote = self.request.GET.get('remote')
        if job_type:
            qs = qs.filter(type=job_type)
        if is_remote:
            qs = qs.filter(is_remote=True)
        return qs

    def perform_create(self, serializer):
        serializer.save(posted_by=self.request.user)

    def get_serializer_context(self):
        return {'request': self.request}


class JobDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = JobPost.objects.all()
    serializer_class = JobPostSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_context(self):
        return {'request': self.request}


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def apply_job(request, pk):
    job = JobPost.objects.get(pk=pk)
    if JobApplication.objects.filter(user=request.user, job=job).exists():
        return Response({'detail': 'Already applied.'}, status=400)

    serializer = JobApplicationSerializer(data=request.data)
    if serializer.is_valid():
        app = serializer.save(user=request.user, job=job)
        Notification.objects.create(
            user=job.posted_by,
            type='job_update',
            message=f"{request.user.username} applied for '{job.title}'",
            entity_id=job.id
        )
        return Response(JobApplicationSerializer(app).data, status=201)
    return Response(serializer.errors, status=400)


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def my_applications(request):
    apps = JobApplication.objects.filter(user=request.user).select_related('job')
    return Response(JobApplicationSerializer(apps, many=True).data)


@api_view(['PUT'])
@permission_classes([permissions.IsAuthenticated])
def update_application_status(request, app_id):
    app = JobApplication.objects.get(pk=app_id, job__posted_by=request.user)
    new_status = request.data.get('status')
    app.status = new_status
    app.save()
    Notification.objects.create(
        user=app.user,
        type='job_update',
        message=f"Your application for '{app.job.title}' is now {new_status}",
        entity_id=app.job.id
    )
    return Response(JobApplicationSerializer(app).data)
