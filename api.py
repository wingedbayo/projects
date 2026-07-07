from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware

from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain.messages import SystemMessage, HumanMessage
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
import base64
from google import genai

from dotenv import load_dotenv
import os

load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(
    model="gpt-5.4-mini",
    streaming=True,
    reasoning={
        "effort": "medium",
        "summary": "detailed"
    },
)

openai_agent = create_agent(
    model="openai:gpt-5.4-mini",
    checkpointer=InMemorySaver(),
)

# gemini_agent = create_agent(
#     model="google_genai:gemini-3.5-flash",
#     checkpointer=InMemorySaver()
# )
gemini = genai.Client()
gemini_interaction_id = []
gemini_environment_id = []

origins = [
    "http://127.0.0.1:8000"
]

api = FastAPI()
api.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =========================================================================================================
class Prompt(BaseModel):
    prompt: str
    unique_id: str | None = None
    # chat_type: str (agentic or normal)

@api.post("/chat/stream", response_class=StreamingResponse)
async def generate_response(prompt: Prompt):
    user_prompt = prompt.prompt
    unique_id = prompt.unique_id
    
    if unique_id is None:
    # ===============    Normal chat (ChatOpenAI)    ===============
        messages = [
            SystemMessage("Return all responses in markdown format. Only use markdown backticks for coding responses."),
            HumanMessage(user_prompt),
        ]
        
        for chunk in llm.stream(messages):
            print(chunk.text, end="", flush=True)
            yield chunk.text
    
    # ===============    Agent chat (create_agent)    ===============
    else:
        config = {
            "configurable": {
                "thread_id": unique_id,
            }
        }
        
        messages = {
            "messages": [
                {
                    "role": "system",
                    "content": "Return all responses in markdown. Only use markdown backticks for coding responses."
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ]
        }
        
        stream = openai_agent.stream_events(messages, config=config, version="v3")
        
        for kind, item in stream.interleave("messages"):
            if kind == "messages":
                for token in item.text:
                    print(token, end="", flush=True)
                    yield token
    
    
# =========================================================================================================

@api.post("/video/chat/first-upload")
async def first_upload(text: str = Form(...), file: UploadFile = File(...), unique_id: str = Form(...)):

    filename = file.filename
    
    print("Uploading file...")
    with open(f"videoAnalytics/static/videoAnalytics/videos/{filename}", "wb") as f:
        content = await file.read()
        base64_content = base64.b64encode(content).decode()
        f.write(content)
    
    yield "File uploaded!"

    # messages = {
    #     "messages": [
    #         {
    #             "role": "user",
    #             "content": [
    #                 {
    #                     "type": "text", 
    #                     "text": text
    #                 },
    #                 {
    #                     "type": "video",
    #                     "base64": base64_content,
    #                     "mime_type": "video/mp4"
    #                 }
    #             ]
    #         }
    #     ]
    # }

    messages = [
        {
            "type": "text",
            "text": text
        },
        {
            "type": "video",
            "data": base64_content,
            "mime_type": "video/mp4"
        }
    ]

    stream = gemini.interactions.create(
        agent="antigravity-preview-05-2026",
        input=messages,
        environment="remote",
        stream=True
    )
    
    print(f"Interaction ID: {stream.id}")
    print(f"Environment ID: {stream.environment_id}")
    
    for event in stream:
        if event.event_type == "step.delta":
            if event.delta.type == "text":
                print(event.delta.text, end="", flush=True)
    
    
    # config = {
    #     "configurable": {
    #         "thread_id": unique_id
    #     }
    # }
    
    # stream = gemini_agent.stream_events(messages, config=config, version="v3")
    
    # for message in stream.messages:
    #     for delta in message.text:
    #         print(delta, end="", flush=True)
    #         yield delta
   