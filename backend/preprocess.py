import spacy
import re

# Load NLP model
nlp = spacy.load("en_core_web_sm")

def preprocess_text(text):

    # Lowercase
    text = text.lower()

    # Remove punctuation
    text = re.sub(r'[^a-zA-Z\s]', '', text)

    # Process text
    doc = nlp(text)

    # Tokenize + Lemmatize
    tokens = [
        token.lemma_
        for token in doc
        if not token.is_stop and token.is_alpha
    ]

    return tokens