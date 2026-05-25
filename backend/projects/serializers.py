from rest_framework import serializers
from .models import Project, ProjectTag, ProjectLike, Comment
from users.serializers import UserPublicSerializer


class CommentSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Comment
        fields = ['id', 'user', 'username', 'content', 'created_at']
        read_only_fields = ['user']


class ProjectTagSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectTag
        fields = ['id', 'tag']


class ProjectSerializer(serializers.ModelSerializer):
    tags = ProjectTagSerializer(many=True, read_only=True)
    like_count = serializers.SerializerMethodField()
    is_liked = serializers.SerializerMethodField()
    owner = serializers.CharField(source='user.username', read_only=True)
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Project
        fields = [
            'id', 'owner', 'title', 'description', 'tech_stack',
            'repo_url', 'live_url', 'thumbnail', 'is_public',
            'tags', 'like_count', 'is_liked', 'comments', 'created_at'
        ]
        read_only_fields = ['user']

    def get_like_count(self, obj):
        return obj.likes.count()

    def get_is_liked(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return obj.likes.filter(user=request.user).exists()
        return False
