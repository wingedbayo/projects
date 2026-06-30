from django.shortcuts import render

# Create your views here.

def chatbot_page(request):
    return render(request, "simpleChatbot/index.html")
