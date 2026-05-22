import json

# Load intents
with open("intents.json", encoding="utf-8") as file:
    data = json.load(file)

def detect_intent(user_input):

    user_input = user_input.lower()

    for intent in data["intents"]:

        for pattern in intent["patterns"]:

            if pattern in user_input:

                return intent

    return None