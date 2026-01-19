from rest_framework.generics import GenericAPIView
# Create your views here.
from rest_framework_simplejwt.views import TokenObtainPairView
from .serializers import LoginSerializer, ProfileSerializer,StudentProfileSerializer
from django.contrib.auth import get_user_model
from rest_framework.views import APIView
from rest_framework import status
from core.response import error_response, success_response
from .models import  StudentProfile
from rest_framework.throttling import AnonRateThrottle
from .permission import get_user_permissions
User = get_user_model()

class LoginView(TokenObtainPairView):
    serializer_class = LoginSerializer


         
class CheckUsernameAPIView(APIView):
    throttle_classes = [AnonRateThrottle]
    def get(self, request):
        username = request.query_params.get('username',)
        if not username:
            return error_response("Username parameter is required", status.HTTP_400_BAD_REQUEST)
        
        username = username.strip().lower()
        exists = User.objects.filter(username=username).exists()
        return success_response({"username": username, "available": not exists}, status.HTTP_200_OK)

class  GetMyPermissionAPIView(APIView):
    def get(self, request):
        user = request.user
        if not user.is_authenticated:
            return error_response("User is not authenticated", status.HTTP_401_UNAUTHORIZED)
        
        permissions = get_user_permissions(user)

        return success_response(data={"permissions": permissions},status= status.HTTP_200_OK)

class BaseProfileCreateView(GenericAPIView):
    profile_name = ""
    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return success_response(data=serializer.data, message=f"{self.profile_name} created successfully.", status=status.HTTP_201_CREATED)

class UserProfileView(BaseProfileCreateView):
    serializer_class= ProfileSerializer
    profile_name= "User profile"

    

class StudentProfileView(BaseProfileCreateView):
    serializer_class = StudentProfileSerializer
    queryset = StudentProfile.objects.all()
    profile_name = "Student Profile"