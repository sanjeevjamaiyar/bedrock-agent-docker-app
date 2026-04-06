
import boto3
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Bedrock Agent Chat API")


# ✅ ADD THIS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],          # allow browser
    allow_methods=["*"],          # POST, OPTIONS, etc.
    allow_headers=["*"],
)


client = boto3.client(
    "bedrock-agent-runtime",
    region_name="ap-southeast-2"
)

AGENT_ID = "DKRBALLGN3"
AGENT_ALIAS_ID = "GBRDRC3FYS"

class ChatRequest(BaseModel):
    session_id: str
    message: str

@app.post("/chat")
def chat(req: ChatRequest):
    response = client.invoke_agent(
        agentId=AGENT_ID,
        agentAliasId=AGENT_ALIAS_ID,
        sessionId=req.session_id,
        inputText=req.message
    )

    output = ""
    for event in response["completion"]:
        if "chunk" in event:
            output += event["chunk"]["bytes"].decode("utf-8")

    return {"response": output}
