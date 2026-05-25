from rest_framework import serializers
from .models import JobPost, JobApplication


class JobPostSerializer(serializers.ModelSerializer):
    poster = serializers.CharField(source='posted_by.username', read_only=True)
    application_count = serializers.SerializerMethodField()
    has_applied = serializers.SerializerMethodField()

    class Meta:
        model = JobPost
        fields = [
            'id', 'poster', 'title', 'company', 'location', 'is_remote',
            'type', 'description', 'requirements', 'stipend', 'deadline',
            'is_active', 'skills', 'application_count', 'has_applied', 'created_at'
        ]
        read_only_fields = ['posted_by']

    def get_application_count(self, obj):
        return obj.applications.count()

    def get_has_applied(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return obj.applications.filter(user=request.user).exists()
        return False


class JobApplicationSerializer(serializers.ModelSerializer):
    job_title = serializers.CharField(source='job.title', read_only=True)
    company = serializers.CharField(source='job.company', read_only=True)

    class Meta:
        model = JobApplication
        fields = ['id', 'job', 'job_title', 'company', 'cover_letter', 'resume', 'status', 'applied_at']
        read_only_fields = ['user', 'status']
