from fastapi import FastAPI
from pydantic import BaseModel

from preprocess import preprocess_text
from symptom_extractor import extract_symptoms
from intent_detector import detect_intent
from response_generator import generate_response

# Create FastAPI app
app = FastAPI()

# Input model
class UserInput(BaseModel):
    message: str

# Home Route
@app.get("/")
def home():

    return {
        "message": "Healthcare Chatbot API Running"
    }

# Chat Route
@app.post("/chat")
def chat(user_input: UserInput):

    # User message
    message = user_input.message

    # NLP preprocessing
    processed_tokens = preprocess_text(message)

    # Symptom extraction
    symptoms = extract_symptoms(message)

    # -------------------------------
    # Intent Handling Logic
    # -------------------------------

    # Emergency symptoms
    emergency_symptoms = [
        "chest pain",
        "shortness of breath"
    ]

    # Default intent
    intent = None

    # Check emergency first
    if any(symptom in emergency_symptoms for symptom in symptoms):

        intent = {
            "tag": "emergency",
            "responses": [
                "⚠️ Your symptoms may require immediate medical attention.",
                "Please contact emergency healthcare services immediately."
            ]
        }

    # If normal symptoms detected
    elif symptoms:

        intent = {
            "tag": "symptom_check",
            "responses": [
                "I understand your symptoms. Please take proper rest and stay hydrated.",
                "Can you tell me if you are experiencing any other symptoms?"
            ]
        }

    # Otherwise detect conversational intent
    else:

        intent = detect_intent(message)

    # Generate chatbot response
    bot_response = generate_response(intent)

    # Response JSON
    response = {

        "user_message": message,

        "processed_tokens": processed_tokens,

        "detected_symptoms": symptoms,

        "intent":
            intent["tag"] if intent else "unknown",

        "bot_response": bot_response
    }

    return response

    # User message
    message = user_input.message

    # NLP preprocessing
    processed_tokens = preprocess_text(message)

    # Symptom extraction
    symptoms = extract_symptoms(message)

    # Intent detection
    intent = detect_intent(message)

    # Generate chatbot response
    bot_response = generate_response(intent)

    # Response JSON
    response = {

        "user_message": message,

        "processed_tokens": processed_tokens,

        "detected_symptoms": symptoms,

        "intent":
            intent["tag"] if intent else "unknown",

        "bot_response": bot_response
    }

    return response