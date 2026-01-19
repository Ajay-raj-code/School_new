from django.urls import path
from .views import (
    StandardAPIView,
    SectionCreateView,
    StudentAcademicYearView
    
)

urlpatterns = [
    path("standards/", StandardAPIView.as_view()),
    path("sections/", SectionCreateView.as_view()),
    path("studentacademicview/",StudentAcademicYearView.as_view()),
]