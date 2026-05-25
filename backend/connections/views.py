from rest_framework import serializers, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.db.models import Q
from .models import Connection
from users.models import User, Notification
from users.serializers import UserPublicSerializer


class ConnectionSerializer(serializers.ModelSerializer):
    requester_name = serializers.CharField(source='requester.username', read_only=True)
    receiver_name = serializers.CharField(source='receiver.username', read_only=True)

    class Meta:
        model = Connection
        fields = ['id', 'requester', 'requester_name', 'receiver', 'receiver_name', 'status', 'created_at']


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def my_connections(request):
    connections = Connection.objects.filter(
        Q(requester=request.user) | Q(receiver=request.user),
        status='accepted'
    )
    return Response(ConnectionSerializer(connections, many=True).data)


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def send_request(request, user_id):
    receiver = User.objects.get(pk=user_id)
    conn, created = Connection.objects.get_or_create(
        requester=request.user,
        receiver=receiver,
        defaults={'status': 'pending'}
    )
    if created:
        Notification.objects.create(
            user=receiver,
            type='connection_request',
            message=f"{request.user.username} sent you a connection request",
            entity_id=request.user.id
        )
    return Response(ConnectionSerializer(conn).data, status=201 if created else 200)


@api_view(['PUT'])
@permission_classes([permissions.IsAuthenticated])
def respond_request(request, pk):
    conn = Connection.objects.get(pk=pk, receiver=request.user)
    action = request.data.get('action')  # 'accept' or 'reject'
    conn.status = 'accepted' if action == 'accept' else 'rejected'
    conn.save()
    if conn.status == 'accepted':
        Notification.objects.create(
            user=conn.requester,
            type='connection_accepted',
            message=f"{request.user.username} accepted your connection request",
            entity_id=request.user.id
        )
    return Response(ConnectionSerializer(conn).data)


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def pending_requests(request):
    pending = Connection.objects.filter(receiver=request.user, status='pending')
    return Response(ConnectionSerializer(pending, many=True).data)


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def suggestions(request):
    """People you may know - users not yet connected."""
    connected_ids = Connection.objects.filter(
        Q(requester=request.user) | Q(receiver=request.user)
    ).values_list('requester_id', 'receiver_id')
    excluded = set()
    for r, rv in connected_ids:
        excluded.add(r)
        excluded.add(rv)
    excluded.add(request.user.id)

    users = User.objects.exclude(id__in=excluded).select_related('profile')[:10]
    return Response(UserPublicSerializer(users, many=True).data)
