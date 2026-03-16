from django.db import models
from core.models import BasePrimaryKeyModel, BaseTimestampedMixin, BaseSoftDeleteMixin
# Create your models here.
class Attendance(BasePrimaryKeyModel):
    student = models.ForeignKey('account.StudentProfile', on_delete=models.CASCADE)
    date = models.DateField()
    checked_in = models.DateTimeField(null=True, blank=True)
    checked_out = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=10, choices=[('present', 'Present'), ('absent', 'Absent')])

    def __str__(self):
        return f"{self.student} - {self.date} - {self.status}"