from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import StreamingResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain.messages import SystemMessage, HumanMessage, AIMessage
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
import base64
from google import genai
import asyncio

from dotenv import load_dotenv
import os

load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(
    model="gpt-5.4-nano-2026-03-17",
    streaming=True,
    reasoning={
        "effort": "medium",
        "summary": "detailed"
    },
)

openai_agent = create_agent(
    model="openai:gpt-5.4-nano-2026-03-17",
    checkpointer=InMemorySaver(),
)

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
    prompt: str | None = None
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
    elif unique_id is not None:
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
class ChatHistoryUUID(BaseModel):
    unique_id: str
    
@api.post("/chat/access-history")
async def get_history(unique_id: ChatHistoryUUID):
    config = {
        "configurable": {
            "thread_id": unique_id.unique_id
        }
    }
    
    human_messages = []
    ai_messages = []
    
    history = openai_agent.get_state(config=config)
    
    try:
        for message in history.values["messages"]:
            if isinstance(message, HumanMessage):
                human_messages.append(message.content)
            
            elif isinstance(message, AIMessage):
                ai_messages.append(message.content[0]["text"])
            
        data = {
            "human": human_messages,
            "ai": ai_messages
        }
        return JSONResponse(data)
    
    except KeyError:
        pass
    
    
    
# =========================================================================================================

@api.post("/video/chat/first-upload")
async def first_upload(text: str = Form(...), file: UploadFile = File(...), unique_id: str = Form(...)):

    filename = file.filename
    
    print("Uploading file...")
    with open(f"videoAnalytics/static/videoAnalytics/videos/{filename}", "wb") as f:
        content = await file.read()
        # base64_content = base64.b64encode(content).decode()
        f.write(content)
    
    yield "File uploaded!"
    
    
   