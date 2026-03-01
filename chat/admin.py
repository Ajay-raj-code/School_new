from django.contrib import admin
from .models import ChatRoom, ChatRoomMember, Message
# Register your models here.
admin.site.register(ChatRoom)
admin.site.register(ChatRoomMember) 
