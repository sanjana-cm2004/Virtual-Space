from rest_framework import serializers
from .models import Post, PostLike, PostComment


class PostCommentSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = PostComment
        fields = ['id', 'username', 'content', 'created_at']
        read_only_fields = ['user']


class PostSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    avatar = serializers.SerializerMethodField()
    like_count = serializers.SerializerMethodField()
    is_liked = serializers.SerializerMethodField()
    comments = PostCommentSerializer(many=True, read_only=True)

    class Meta:
        model = Post
        fields = [
            'id', 'username', 'avatar', 'content',
            'image', 'video', 'link_url', 'link_title',
            'like_count', 'is_liked', 'comments', 'created_at'
        ]
        read_only_fields = ['user']

    def get_avatar(self, obj):
        try:
            if obj.user.profile.avatar:
                request = self.context.get('request')
                return request.build_absolute_uri(obj.user.profile.avatar.url)
        except Exception:
            pass
        return None

    def get_like_count(self, obj):
        return obj.likes.count()

    def get_is_liked(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return obj.likes.filter(user=request.user).exists()
        return False
