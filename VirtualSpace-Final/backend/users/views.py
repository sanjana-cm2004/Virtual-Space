from rest_framework import generics, status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.db.models import Q
from .models import User, Profile, Skill, UserSkill, Notification
from .serializers import (
    RegisterSerializer, ProfileSerializer, SkillSerializer,
    UserSkillSerializer, UserPublicSerializer, NotificationSerializer
)


# ── Auth ──────────────────────────────────────────────────────────────────────

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


# ── Users / Profiles ──────────────────────────────────────────────────────────

class UserDetailView(generics.RetrieveAPIView):
    queryset = User.objects.all()
    serializer_class = UserPublicSerializer
    permission_classes = [permissions.IsAuthenticated]


class MyProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = ProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        profile, _ = Profile.objects.get_or_create(user=self.request.user)
        return profile


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def search_users(request):
    q = request.GET.get('q', '')
    users = User.objects.filter(
        Q(username__icontains=q) |
        Q(profile__full_name__icontains=q) |
        Q(profile__institution__icontains=q)
    ).select_related('profile').exclude(id=request.user.id)[:20]
    return Response(UserPublicSerializer(users, many=True).data)


# ── Skills ────────────────────────────────────────────────────────────────────

class SkillListView(generics.ListCreateAPIView):
    queryset = Skill.objects.all()
    serializer_class = SkillSerializer
    permission_classes = [permissions.IsAuthenticated]


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def add_user_skill(request):
    skill_id = request.data.get('skill_id')
    proficiency = request.data.get('proficiency', 'beginner')
    skill = Skill.objects.get(id=skill_id)
    us, created = UserSkill.objects.get_or_create(
        user=request.user, skill=skill,
        defaults={'proficiency': proficiency}
    )
    return Response(UserSkillSerializer(us).data, status=201 if created else 200)


@api_view(['DELETE'])
@permission_classes([permissions.IsAuthenticated])
def remove_user_skill(request, skill_id):
    UserSkill.objects.filter(user=request.user, skill_id=skill_id).delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def endorse_skill(request, user_id, skill_id):
    us = UserSkill.objects.get(user_id=user_id, skill_id=skill_id)
    us.endorse_count += 1
    us.save()
    Notification.objects.create(
        user_id=user_id,
        type='endorsement',
        message=f"{request.user.username} endorsed your {us.skill.name} skill",
        entity_id=skill_id
    )
    return Response({'endorse_count': us.endorse_count})


# ── Notifications ─────────────────────────────────────────────────────────────

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def my_notifications(request):
    notifs = Notification.objects.filter(user=request.user)[:30]
    return Response(NotificationSerializer(notifs, many=True).data)


@api_view(['PUT'])
@permission_classes([permissions.IsAuthenticated])
def mark_all_read(request):
    Notification.objects.filter(user=request.user, is_read=False).update(is_read=True)
    return Response({'status': 'ok'})
