from django.db import models
from core.models import BasePrimaryKeyModel, BaseSoftDeleteMixin

# Create your models here.
class ChatRoom(BasePrimaryKeyModel):
    TYPE_CATEGORY = [
        ("private", "private"), 
        ("group", "group"),
    ]

    name = models.CharField(max_length=255, null=True, blank=True)
    type = models.CharField(
        max_length=10,
        choices=TYPE_CATEGORY,
        default="private"
    )
    last_message= models.ForeignKey(
        "Message",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="last_message"
    )

    def __str__(self):
        return self.name
    
class ChatRoomMember( BasePrimaryKeyModel):
    
    chat_room = models.ForeignKey(
        ChatRoom,
        on_delete=models.CASCADE,
        related_name="memberships"
    )
    user = models.ForeignKey(
        "account.User",
        on_delete=models.CASCADE,
        related_name="chat_memberships"
    )

    can_send_message = models.BooleanField(default=True)
    is_admin = models.BooleanField(default=False)
    joined_at = models.DateTimeField(auto_now_add=True)
    last_viewed_at = models.DateTimeField( null=True, blank=True)

    class Meta:
        unique_together = ("chat_room", "user")

    def __str__(self):
        return f"{self.user} in {self.chat_room}"

    
class Message( BasePrimaryKeyModel):
    TYPE_CATEGORY = [
        ("text", "text"),
        ("url_img", "url_img"),
    ]
    chat_room = models.ForeignKey(ChatRoom, related_name='messages', on_delete=models.CASCADE)
    sender = models.ForeignKey('account.User', related_name='messages', on_delete=models.CASCADE)
    content_type = models.CharField(
        max_length=10,
        choices=TYPE_CATEGORY,    
    )
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f'Message from {self.sender} in {self.chat_room}'