from email import message
import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from .models import ChatRoom, Message, ChatRoomMember

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_name = self.scope['url_route']['kwargs']['room_name']
        self.room_group_name = f'chat_{self.room_name}'
        self.user = self.scope["user"]

        if not self.user.is_authenticated:
            await self.close()
            return
        
        room_exists = await self.room_exists(self.room_name)
        if not room_exists:
            await self.close()
            return
        # Join room group
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )

        await self.accept()
        old_messages = await self.get_old_messages(self.room_name)

        # Send messages to this user only
        await self.send(text_data=json.dumps(old_messages))

    async def disconnect(self, close_code):
        # Leave room group
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    # Receive message from WebSocket
    async def receive(self, text_data):
        text_data_json = json.loads(text_data)
        message = text_data_json['content']

        # Send message to room group
        await self.channel_layer.group_send(
            self.room_group_name,
            {

                'type': 'chat_message',
                'content': message
            }
        )

    # Receive message from room group
    async def chat_message(self, event):
        message = event['content']
        
        # Save message to database
        await self.save_message(self.room_name, message)
        # Send message to WebSocket
        await self.send(text_data=json.dumps({
            'content': message
        }))

    @database_sync_to_async
    def room_exists(self, room_name):
        print(f"Checking if room {room_name} exists")
        print(f"self user is {self.user.id}")
        return ChatRoom.objects.filter(id=room_name).exists()
    
    @database_sync_to_async
    def save_message(self, room_name, message):
        print(f"Saving message to database: {message}")
        chat_room = ChatRoom.objects.get(id=room_name)
        sender = self.scope["user"]
        msg = Message.objects.create(chat_room=chat_room, sender=sender, content_type="text", content=message)
        ChatRoom.objects.filter(id=room_name).update(last_message=msg)
        return msg
    
    @database_sync_to_async
    def get_old_messages(self, room_name):
        chat_room = ChatRoom.objects.get(id=room_name)
        messages =Message.objects.filter(chat_room=chat_room).order_by('timestamp')
        
        return [
            {
                'sender': message.sender.username,
                'content': message.content,
                'timestamp': message.timestamp.isoformat()
            }
            for message in messages
        ]