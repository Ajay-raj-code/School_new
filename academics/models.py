from django.db import models
from core.models import BasePrimaryKeyModel,BaseTimestampedMixin,BaseSoftDeleteMixin,School,FinancialYear
# Create your models here.
from account.models import StudentProfile
class  Standard(BasePrimaryKeyModel,BaseSoftDeleteMixin):
    school = models.ForeignKey(
        School,on_delete=models.CASCADE, related_name="school_standard"
    )
    name = models.CharField(max_length=10,null=False,blank=False,)
    order= models.PositiveIntegerField()

    class Meta:
        unique_together = ("school", "name")
        ordering = ["order"]

    def __str__(self):
        return f"{self.school.name} - {self.name}"
    
class Section(BasePrimaryKeyModel,BaseSoftDeleteMixin):
    standard = models.ForeignKey(
        Standard , on_delete=models.CASCADE, related_name="standard_section" 
    )

    name = models.CharField(max_length=2)  # A, B, C
    capacity = models.PositiveIntegerField(default=30)

    class Meta:
        unique_together = ("standard", "name")

    def __str__(self):
        return f"{self.standard.name} - {self.name}"
    
class StudentAcademicYear(BasePrimaryKeyModel,BaseSoftDeleteMixin):
    student = models.ForeignKey(StudentProfile,on_delete=models.CASCADE, related_name='student_academic_year')
    financial_year  = models.ForeignKey(FinancialYear,on_delete=models.CASCADE,related_name='student_financial_year')
    standard = models.ForeignKey(Standard,on_delete=models.CASCADE,related_name='student_standard')
    section = models.ForeignKey(Section, on_delete=models.CASCADE,related_name='student_section')
    is_promoted = models.BooleanField(default=False)

    class Meta:
        unique_together = ("student", "financial_year")

    def __str__(self):
        return f"{self.student} - {self.standard} ({self.financial_year})"  