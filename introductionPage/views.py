from django.shortcuts import render
import os
from dotenv import load_dotenv

from .models import Project

load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

# Create your views here.

def welcome(request):
    projects_querysets = Project.objects.all()
    projects = {}
    
    for project in projects_querysets:
        project_name = project.name
        attribute_name = project_name.lower().replace(" ", "_")
        project_description = list(filter(None, project.description.split("\r\n")))
        
        projects[attribute_name] = {"name": project_name, "description": project_description}
        
    return render(request, "introductionPage/index.html", context={"projects": projects})
    