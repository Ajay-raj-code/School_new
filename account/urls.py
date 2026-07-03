from django.urls import path
from .views import UserProfileView, LoginView, CheckUsernameAPIView, StudentProfileView, GetMyPermissionAPIView, SearchUserAPIView, UploadProfilePictureAPIView, MyProfileView
from rest_framework_simplejwt.views import (
    TokenRefreshView,
)

#this is modify by tushar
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
    path('search-user/', SearchUserAPIView.as_view(), name='search_user'),
    path('upload-profile-picture/', UploadProfilePictureAPIView.as_view(), name='upload_profile_picture'),
    path('my-profile/', MyProfileView.as_view(), name='my_profile'),

]   