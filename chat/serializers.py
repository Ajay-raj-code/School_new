from .models import ChatRoom, ChatRoomMember, Message
from rest_framework import serializers

class MessageSerializer(serializers.ModelSerializer):
    sender_name = serializers.CharField(source="sender.name", read_only=True)

    class Meta:
        model = Message
        fields = [
            "id",
            "chat_room",
            "sender",
            "sender_name",
            "content_type",
            "content",
            "timestamp",
        ]
class ChatRoomMemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChatRoomMember
        fields = ["user", "can_send_message"]

class ChatRoomSerializer(serializers.ModelSerializer):
    members = ChatRoomMemberSerializer(many=True, write_only=True)
    last_message = MessageSerializer(read_only=True)


    class Meta:
        model = ChatRoom
        fields = ["id", "name", "type", "members", "last_message"]
        read_only_fields = ["id", "last_message"]

    def create(self, validated_data):
        request = self.context["request"]
        print("check point 1")
        members_data = validated_data.pop("members")
        print(validated_data)
        print("check point 2")
        print(validated_data["type"])
        if validated_data["type"] == "private" :
            print("check point 3")
            creator = request.user
            other_user = members_data[0]["user"]

            # check if private chat already exists
            existing_room = ChatRoom.objects.filter(
                type="private",
                memberships__user=creator
            ).filter(
                memberships__user=other_user
            ).first()

            if existing_room:
                return {"room": existing_room, "created": False}
        
        chat_room = ChatRoom.objects.create(**validated_data)
        print(chat_room)
        # auto add creator
        ChatRoomMember.objects.create(
            chat_room=chat_room,
            user=request.user,
            can_send_message=True,
            is_admin=True
        )

        # add other members
        for member in members_data:
            ChatRoomMember.objects.create(
                chat_room=chat_room,
                user=member["user"],
                can_send_message=True,
                is_admin=False
            )

        return {"room": chat_room, "created": True}
    
    def validate(self, data):
        if data["type"] == "private" and len(data["members"]) != 1:
            raise serializers.ValidationError(
                "Private chat must contain exactly one user."
            )
        return data