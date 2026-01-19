from core.response import error_response , success_response
from account.permission import check_permission 



# Create your views here.
from rest_framework import generics
from .models import Standard, Section
from .serializer import (
    StandardSerializer,
    SectionSerializer,
    StudentAcademicSerializer
)

class StandardAPIView(generics.GenericAPIView):
    serializer_class = StandardSerializer

    def get(self, request):
        school_code = request.user.school_id
        standards = Standard.objects.filter(school_code=school_code).order_by('order')
        serializer = self.get_serializer(standards, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        print("Request data:", request.data)

        # 1️⃣ Permission check FIRST
       

        # 2️⃣ Validate data
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        # 3️⃣ Inject school safely
        serializer.save(school=request.user.school_id)

        return success_response(status=201,message="success",data=serializer.data)


class SectionCreateView(generics.CreateAPIView):
    serializer_class = SectionSerializer
    def post(self, request):
        print("Request data:", request.data)

        # 1️⃣ Permission check FIRST
       

        # 2️⃣ Validate data
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
       
        return success_response(status=201,message="success",data=serializer.data)

class StudentAcademicYearView(generics.GenericAPIView):
    serializer_class= StudentAcademicSerializer
    def post(self, request):
       
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        # 3️⃣ Inject school safely
        serializer.save()

        return success_response(status=201,message="success",data=serializer.data)

