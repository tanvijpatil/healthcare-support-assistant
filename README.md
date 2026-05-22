# 🩺 Healthcare Support Chatbot using NLP

An Intent-Based Conversational Healthcare Chatbot developed using Natural Language Processing (NLP).

The chatbot allows users to describe symptoms, receive healthcare guidance, detect emergency situations, and interact through a conversational chat interface.

---

# 🚀 Features

* Conversational healthcare chatbot
* Intent-based response system
* Symptom extraction from user input
* Emergency symptom detection
* NLP preprocessing using SpaCy
* Interactive Streamlit chatbot UI
* FastAPI backend integration
* Healthcare guidance and tips
* Mental health support responses
* Chat history support

---

# 🛠️ Technology Stack

| Technology         | Purpose                         |
| ------------------ | ------------------------------- |
| Python             | Core programming language       |
| Streamlit          | Frontend chatbot user interface |
| FastAPI            | Backend API development         |
| SpaCy              | NLP preprocessing               |
| Pattern Matching   | Intent detection                |
| Symptom Extraction | Detect healthcare symptoms      |

---

# 🧠 NLP Concepts Used

* Tokenization
* Stopword Removal
* Lemmatization
* Intent Detection
* Symptom Extraction

---

# 📂 Project Structure

```plaintext
healthcare-support-assistant/
│
├── backend/
│   ├── app.py
│   ├── preprocess.py
│   ├── symptom_extractor.py
│   ├── symptom_list.py
│   ├── intent_detector.py
│   ├── response_generator.py
│   └── intents.json
│
├── frontend/
│   └── streamlit_app.py
│
├── requirements.txt
└── README.md
```

---

# ⚙️ Project Workflow

```plaintext
User Input
     ↓
Streamlit Frontend
     ↓
FastAPI Backend
     ↓
NLP Preprocessing
     ↓
Symptom Extraction
     ↓
Intent Detection
     ↓
Response Generation
     ↓
Chatbot Reply
```

---

# ▶️ How to Run the Project

## 1. Clone Repository

```bash
git clone https://github.com/tanvijpatil/healthcare-support-assistant.git
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

---

## 3. Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 5. Download SpaCy Model

```bash
python -m spacy download en_core_web_sm
```

---

# ▶️ Run Backend

```bash
cd backend
uvicorn app:app --reload
```

Backend runs at:

```plaintext
http://127.0.0.1:8000
```

---

# ▶️ Run Frontend

Open another terminal:

```bash
cd frontend
streamlit run streamlit_app.py
```

Frontend runs at:

```plaintext
http://localhost:8501
```

---

# 📌 Sample Test Inputs

* hello
* i have fever and headache
* chest pain
* give me health tips
* thank you
* i feel stressed
* i need a doctor
* bye

---

# ⚠️ Disclaimer

This chatbot provides basic healthcare assistance and is not a substitute for professional medical advice.

---

# 🔮 Future Enhancements

* Disease prediction
* Doctor recommendation
* Voice assistant integration
* Multilingual support
* AI/ML-based intent detection

---

# 👩‍💻 Project Type

Intent-Based NLP Healthcare Chatbot
