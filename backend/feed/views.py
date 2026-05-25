from rest_framework import generics, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.db.models import Q
from .models import Post, PostLike, PostComment
from .serializers import PostSerializer, PostCommentSerializer
from connections.models import Connection


class FeedView(generics.ListAPIView):
    """Returns posts from the user + their connections."""
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        connected_ids = Connection.objects.filter(
            Q(requester=user) | Q(receiver=user),
            status='accepted'
        ).values_list('requester_id', 'receiver_id')

        friend_ids = set()
        for r, rv in connected_ids:
            friend_ids.add(r)
            friend_ids.add(rv)
        friend_ids.add(user.id)

        return Post.objects.filter(user_id__in=friend_ids).select_related('user__profile')

    def get_serializer_context(self):
        return {'request': self.request}


class PostCreateView(generics.CreateAPIView):
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def get_serializer_context(self):
        return {'request': self.request}


class PostDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_context(self):
        return {'request': self.request}


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def toggle_like(request, pk):
    post = Post.objects.get(pk=pk)
    like, created = PostLike.objects.get_or_create(post=post, user=request.user)
    if not created:
        like.delete()
        return Response({'liked': False, 'like_count': post.likes.count()})
    return Response({'liked': True, 'like_count': post.likes.count()})


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def add_comment(request, pk):
    post = Post.objects.get(pk=pk)
    serializer = PostCommentSerializer(data=request.data)
    if serializer.is_valid():
        comment = serializer.save(user=request.user, post=post)
        return Response(PostCommentSerializer(comment).data, status=201)
    return Response(serializer.errors, status=400)
