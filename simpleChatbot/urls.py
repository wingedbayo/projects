from django.urls import path
from . import views

app_name = "simpleChatbot"

urlpatterns = [
    path("", views.chatbot_page, name="chatbot"),
    path("save-chat", views.save_chat, name="save-chat"),
]
