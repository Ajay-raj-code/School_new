from django.urls import path
from .views import ChatRoomCreateView  ,ChatRoomListView




urlpatterns = [
    #Login API endpoint
    path('create_room/', ChatRoomCreateView.as_view(), name='create_chat_room'),
    path('list_rooms/', ChatRoomListView.as_view(), name='list_chat_rooms'),

]   