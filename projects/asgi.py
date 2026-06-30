"""
ASGI config for projects project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'projects.settings')

application = get_asgi_application()


# from fastapi import FastAPI
# from fastapi.sse import EventSourceResponse
# from fastapi.middleware.cors import CORSMiddleware
# from pydantic import BaseModel
# from a2wsgi import WSGIMiddleware

# from dotenv import load_dotenv
# import os

# load_dotenv()
# os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")


# api = FastAPI()

# # class Prompt(BaseModel):
# #     prompt: str
# testing = [1, 2, 3]
# @api.get("/chat/stream", response_class=EventSourceResponse)
# def generate_response(prompt: str):
#     print(prompt)
#     for item in testing:
#         yield item
