from rest_framework import generics, status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.db.models import Q
from django.core.mail import send_mail
from django.conf import settings
from django.utils.crypto import get_random_string
from django.utils import timezone
import datetime
from .models import User, Profile, Skill, UserSkill, Notification, PasswordResetToken
from .serializers import (
    RegisterSerializer, ProfileSerializer, SkillSerializer,
    UserSkillSerializer, UserPublicSerializer, NotificationSerializer
)


# ── Auth ──────────────────────────────────────────────────────────────────────

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def logout(request):
    """Logout the current user"""
    from rest_framework.authtoken.models import Token
    try:
        token = Token.objects.get(user=request.user)
        token.delete()
    except Token.DoesNotExist:
        pass
    return Response({'detail': 'Successfully logged out.'}, status=status.HTTP_200_OK)


# ── Forgot Password ───────────────────────────────────────────────────────────

@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def forgot_password(request):
    email = request.data.get('email', '').strip()
    if not email:
        return Response({'detail': 'Email is required.'}, status=400)

    try:
        user = User.objects.get(email=email)
    except User.DoesNotExist:
        # Don't reveal if email exists or not (security)
        return Response({'detail': 'If this email is registered, a reset link has been sent.'})

    # Delete old tokens for this user
    PasswordResetToken.objects.filter(user=user).delete()

    # Create new token
    token = get_random_string(64)
    PasswordResetToken.objects.create(user=user, token=token)

    # Build reset link
    reset_link = f"{settings.FRONTEND_URL}/reset-password/?token={token}"

    # Send email
    send_mail(
        subject='Reset Your VirtualSpace Password',
        message=f"""Hi {user.username},

You requested a password reset for your VirtualSpace account.

Click the link below to reset your password (valid for 1 hour):

{reset_link}

If you did not request this, you can safely ignore this email.

— VirtualSpace Team
""",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[email],
        fail_silently=False,
    )

    return Response({'detail': 'If this email is registered, a reset link has been sent.'})


@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def reset_password(request):
    token = request.data.get('token', '').strip()
    new_password = request.data.get('password', '').strip()

    if not token or not new_password:
        return Response({'detail': 'Token and password are required.'}, status=400)

    if len(new_password) < 8:
        return Response({'detail': 'Password must be at least 8 characters.'}, status=400)

    try:
        reset_obj = PasswordResetToken.objects.get(token=token)
    except PasswordResetToken.DoesNotExist:
        return Response({'detail': 'Invalid or expired reset link.'}, status=400)

    # Check if token is expired (1 hour)
    expiry = reset_obj.created_at + datetime.timedelta(hours=1)
    if timezone.now() > expiry:
        reset_obj.delete()
        return Response({'detail': 'Reset link has expired. Please request a new one.'}, status=400)

    # Reset the password
    user = reset_obj.user
    user.set_password(new_password)
    user.save()
    reset_obj.delete()

    return Response({'detail': 'Password reset successful! You can now sign in.'})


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
