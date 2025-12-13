import sys
import os
from fastapi import FastAPI, Request
from pydantic import BaseModel

# Add src to path to allow imports if running directly
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.core.bot_logic import BotLogic

app = FastAPI(title="AI Arogya Sahayak Bot")
bot = BotLogic()

class WebhookPayload(BaseModel):
    # Simplified payload structure for testing
    message: str
    user_id: str

@app.get("/")
def health_check():
    return {"status": "active", "service": "whatsapp-bot"}

@app.post("/webhook")
async def receive_message(payload: WebhookPayload):
    """
    Simulated Webhook endpoint. 
    Real WhatsApp webhook validation is complex involving verification tokens.
    """
    response_text = bot.process_message(payload.message, payload.user_id)
    return {"response": response_text}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
