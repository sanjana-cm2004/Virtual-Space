from rest_framework import generics, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.utils import timezone
from .models import Course, Enrollment, LessonCompletion, Lesson
from .serializers import CourseSerializer, EnrollmentSerializer
from users.models import UserSkill, Notification


class CourseListCreateView(generics.ListCreateAPIView):
    serializer_class = CourseSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Course.objects.filter(is_published=True)

    def perform_create(self, serializer):
        serializer.save(teacher=self.request.user)

    def get_serializer_context(self):
        return {'request': self.request}


class CourseDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_context(self):
        return {'request': self.request}


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def enroll(request, pk):
    course = Course.objects.get(pk=pk)
    enrollment, created = Enrollment.objects.get_or_create(user=request.user, course=course)
    if created:
        Notification.objects.create(
            user=request.user,
            type='course_enrolled',
            message=f"You enrolled in '{course.title}'",
            entity_id=course.id
        )
    return Response(EnrollmentSerializer(enrollment).data, status=201 if created else 200)


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def my_enrollments(request):
    enrollments = Enrollment.objects.filter(user=request.user).select_related('course')
    return Response(EnrollmentSerializer(enrollments, many=True).data)


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def complete_lesson(request, lesson_id):
    lesson = Lesson.objects.get(pk=lesson_id)
    LessonCompletion.objects.get_or_create(user=request.user, lesson=lesson)

    # Recalculate course progress
    course = lesson.module.course
    enrollment = Enrollment.objects.get(user=request.user, course=course)
    total_lessons = Lesson.objects.filter(module__course=course).count()
    done = LessonCompletion.objects.filter(
        user=request.user, lesson__module__course=course
    ).count()

    progress = int((done / total_lessons) * 100) if total_lessons else 0
    enrollment.progress = progress

    if progress == 100:
        enrollment.completed_at = timezone.now()
        # Auto-endorse skills
        for skill in course.skills.all():
            us, _ = UserSkill.objects.get_or_create(
                user=request.user, skill=skill,
                defaults={'proficiency': 'beginner'}
            )
            us.endorse_count += 1
            us.save()
        Notification.objects.create(
            user=request.user,
            type='course_completed',
            message=f"🎉 You completed '{course.title}'!",
            entity_id=course.id
        )

    enrollment.save()
    return Response({'progress': progress, 'completed': progress == 100})
