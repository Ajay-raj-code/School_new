from rest_framework import serializers
from .models import Attendance
from account.permission import check_permission

from rest_framework import serializers
from account.models import StudentProfile
from .models import Attendance


from rest_framework import serializers


class AttendanceMarkSerializer(serializers.Serializer):

    attendance_id = serializers.CharField(max_length=12)

    def validate_attendance_id(self, value):

        if not value:
            raise serializers.ValidationError("attendance_id is required")

        return value