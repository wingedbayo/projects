from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware

from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain.messages import SystemMessage, HumanMessage
from langgraph.checkpoint.memory import InMemorySaver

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
    checkpointer=InMemorySaver()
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
    prompt: str
    unique_id: str
    # chat_type: str (agentic or normal)

@api.post("/chat/stream", response_class=StreamingResponse)
async def generate_response(prompt: Prompt):
    user_prompt = prompt.prompt
    unique_id = prompt.unique_id
    
    config = {
        "configurable": {
            "thread_id": unique_id,
        }
    }
    
    # ===============    Normal chat (ChatOpenAI)    ===============
    # messages = [
    #     SystemMessage("Return all responses in markdown format."),
    #     HumanMessage(user_prompt),
    # ]
    
    # for chunk in llm.stream(messages):
    #     print(chunk.text, end="", flush=True)
    #     yield chunk.text
    
    # ===============    Agent chat (create_agent)    ===============
    messages = {
        "messages": [
            {
                "role": "system",
                "content": "Return all responses in markdown."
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
    
    pass

@api.post("/test-upload")
async def file_upload(text: str = Form(...), file: UploadFile = File(...), unique_id: str = Form(...)):
    content = await file.read()
    filename = file.filename
    
    with open(f"videoAnalytics/static/videoAnalytics/videos/{filename}", "wb") as f:
        f.write(content)
        full_file_path = f"videoAnalytics/static/videoAnalytics/videos/{filename}"
        
    print(text)
    print(unique_id)
    print(full_file_path)