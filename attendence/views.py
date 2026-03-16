from rest_framework import generics, status
from rest_framework.response import Response
from .models import Attendance
from .serializer import AttendanceMarkSerializer
from account.models import StudentProfile



class AttendanceMarkView(generics.GenericAPIView):

    serializer_class = AttendanceMarkSerializer

    def post(self, request):

        attendence_id = request.data.get("attendence_id")
        print(attendence_id)
        if not attendence_id:
            return Response(
                {"error": "attendence_id required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        attendance = mark_attendance(attendence_id)

        if not attendance:
            return Response(
                {"error": "Invalid attendance ID"},
                status=status.HTTP_404_NOT_FOUND
            )

        # serializer = self.get_serializer(attendance)

        return Response(attendance.id, status=status.HTTP_200_OK )

from account.models import StudentProfile
from django.utils import timezone
from datetime import timedelta
from .models import Attendance

def mark_attendance(attendence_id):
    now = timezone.now()
    
    today = timezone.now().date()
    print("check 1")
    print(now)

    try:
        student = StudentProfile.objects.get(attendence_id=attendence_id)
    except StudentProfile.DoesNotExist:
        return None
    print("check 2")
    attendance, created = Attendance.objects.get_or_create(
        student=student,
        date=today,
        defaults={
            "checked_in": now,
            "status": "present"
        }
    )
    print("check 3")

    if not created:
        print("check 5")
        if attendance.checked_in and (now - attendance.checked_in) < timedelta(minutes=5):
            print(attendance.checked_in)
            print(attendance.checked_in + timedelta(minutes=5))
            return attendance
        print("check 6")
        if attendance.checked_out is None:
            attendance.checked_out = now
            attendance.save()
    print("check 4")
    return attendance