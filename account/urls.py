from django.urls import path
from .views import UserProfileView, LoginView, CheckUsernameAPIView, StudentProfileView, GetMyPermissionAPIView
from rest_framework_simplejwt.views import (
    TokenRefreshView,
)


urlpatterns = [
    #Login API endpoint
    path('login/', LoginView.as_view(), name='token_obtain_pair'),
    #Token refresh endpoint
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    #Username availability check endpoint
    path('check-username/', CheckUsernameAPIView.as_view(), name='check_username'),
    #Student profile endpoint
    path('student-profile/', StudentProfileView.as_view(), name='student_profile'),
    #User profile endpoint
    path('user-profile/', UserProfileView.as_view(), name='user_profile'),
    path('check-my-permission/', GetMyPermissionAPIView.as_view(), name='check_my_permission'),

]   