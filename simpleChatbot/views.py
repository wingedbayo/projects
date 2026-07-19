from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Chat
from .forms import ChatForm
import json
from asgiref.sync import sync_to_async

# Create your views here.

# @sync_to_async
def chatbot_page(request):
            
    # Retrieve chat history
    chat_history = Chat.objects.all()
    
    return render(request, "simpleChatbot/index.html", context={"histories": chat_history})


@sync_to_async
def save_chat(request):
    if request.method == "POST":
        
        data = ChatForm(json.loads(request.read()))
        count = len(Chat.objects.all()) + 1
        # print(data)

        if data.is_valid():
            chat_data = data.cleaned_data
            
            chat_uuid = chat_data["chat_uuid"]
            chat_title = f"My Chat {count}"
            
            chat_info = Chat.objects.create(chat_uuid=chat_uuid, chat_title=chat_title)
            chat_info.asave()
            
            return HttpResponse()
