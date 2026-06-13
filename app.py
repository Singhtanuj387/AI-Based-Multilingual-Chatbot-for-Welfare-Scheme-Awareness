from fastapi import FastAPI, Request, Form
from twilio.twiml.messaging_response import MessagingResponse
from bot_logic import ChatbotManager
import uvicorn

app = FastAPI(title="Welfare Scheme Chatbot Webhook")
bot_manager = ChatbotManager()

@app.get("/")
def read_root():
    return {"message": "Webhook is running"}

@app.post("/webhook")
async def twilio_webhook(From: str = Form(...), Body: str = Form(...)):
    """
    Twilio sends a POST request here when a message is received on WhatsApp.
    From: The sender's phone number (used as session ID)
    Body: The text message sent by the user
    """
    # Get bot response
    reply_text = bot_manager.get_response(session_id=From, user_message=Body)
    
    # Format response for Twilio
    resp = MessagingResponse()
    resp.message(reply_text)
    
    return str(resp)

if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
