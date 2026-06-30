from django.shortcuts import render
from django.http import StreamingHttpResponse
from django_eventstream import send_event
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")


# Create your views here.

def welcome(request):
    return render(request, "introductionPage/index.html")
    