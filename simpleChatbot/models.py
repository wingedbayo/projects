from django.db import models

# Create your models here.

class Chat(models.Model):
    chat_uuid = models.CharField("Chat UUID", null=False, blank=False)
    chat_title = models.CharField("Chat Title", null=False, blank=False)
    
    def __str__(self):
        return self.chat_title