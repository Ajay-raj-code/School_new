from django.urls import path

from .views import AttendanceMarkView




urlpatterns = [
    #Login API endpoint
    path('mark_attendance/', AttendanceMarkView.as_view(), name='mark_attendance'),

]   