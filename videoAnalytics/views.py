from django.shortcuts import render

# Create your views here.
def va_home(request):
    return render(request, "videoAnalytics/index.html")
