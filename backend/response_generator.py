import random

def generate_response(intent):

    if intent:
        return random.choice(intent["responses"])

    return (
        "I'm sorry, I couldn't understand your query properly."
    )