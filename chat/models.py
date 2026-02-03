from django.db import models

# Create your models here.
class ChatRoom(models.Model):
    name = models.CharField(max_length=255)
    participants = models.ManyToManyField('account.User', related_name='chat_rooms')
    def __str__(self):
        return self.name
    

class Message(models.Model):
    chat_room = models.ForeignKey(ChatRoom, related_name='messages', on_delete=models.CASCADE)
    sender = models.ForeignKey('account.User', related_name='messages', on_delete=models.CASCADE)
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f'Message from {self.sender} in {self.chat_room}'