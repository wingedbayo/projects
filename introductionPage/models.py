from django.db import models

# Create your models here.

class Project(models.Model):
    name = models.CharField("Project name", null=False, blank=False, default="project")
    description = models.TextField("Project description", null=False, blank=False)
    
    def __str__(self):
        return self.name
