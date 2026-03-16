from django.shortcuts import render
from core.response import error_response, success_response
# Create your views here.
from rest_framework.generics import GenericAPIView
from .serializers import ChatRoomSerializer
from rest_framework import status
from .models import ChatRoomMember, ChatRoom
class ChatRoomCreateView(GenericAPIView):
    serializer_class = ChatRoomSerializer

    def post(self, request):
        print(request.data)
        
        serializer = self.get_serializer(data=request.data)
        
        print("check point 1")
        serializer.is_valid(raise_exception=True)
        print(serializer.validated_data)
        result = serializer.save()

        room = result["room"]
        created = result["created"]

        if created:
            return success_response(
                data={"room": ChatRoomSerializer(room).data},
                message="Chat room created successfully",
                status=status.HTTP_201_CREATED
            )

        return success_response(
            data={"room": ChatRoomSerializer(room).data},
            message="Chat room already exists",
            status=status.HTTP_200_OK
        )
    

class ChatRoomListView(GenericAPIView):
    serializer_class = ChatRoomSerializer
    def get(self, request):
        user=request.user
        # rooms = ChatRoomMember.objects.filter(user=user).select_related("chat_room").order_by("-joined_at")
        rooms = ChatRoom.objects.filter(memberships__user=user).select_related("last_message", "last_message__sender").order_by("-memberships__joined_at")
        print(rooms)
        serializer = self.get_serializer(rooms, many=True)
        return success_response(
            data={"rooms": serializer.data},
            message="Chat rooms retrieved successfully",
            status=status.HTTP_200_OK
        )