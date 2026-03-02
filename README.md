# 🤖 AI Chatbot

> An intelligent conversational assistant powered by PyTorch, Hugging Face Transformers, NLTK, and Flask — with real-time NLP intent recognition and a responsive web UI.

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.1.3-black?style=flat-square&logo=flask)
![PyTorch](https://img.shields.io/badge/PyTorch-2.10.0-EE4C2C?style=flat-square&logo=pytorch)
![Transformers](https://img.shields.io/badge/Transformers-5.2.0-FFD21E?style=flat-square&logo=huggingface)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## 📌 Table of Contents

- [Features](#-features)
- [Project Structure](#-project-structure)
- [How It Works](#-how-it-works)
- [Getting Started](#-getting-started)
- [Dependencies](#-dependencies)
- [Configuration](#-configuration)
- [Contributing](#-contributing)

---

## ✨ Features

- 🧠 **NLP-Powered** — Intent recognition and entity extraction using NLTK and Hugging Face Transformers
- ⚡ **Real-Time Responses** — REST API via Flask delivers fast chat responses in the browser
- 📚 **FAQ Matching** — Smart fallback to FAQ dataset when no intent is matched with confidence
- 🗄️ **Database Support** — Stores and retrieves conversation history with a pluggable database layer
- 🌐 **Web Interface** — Responsive HTML/CSS/JS chat UI served directly by the Flask backend
- 🧩 **Modular Design** — Each engine (NLP, AI, Model, FAQ) is cleanly separated for easy extension

---

## 📁 Project Structure

```
AI_CHATBOT/
├── static/
│   ├── script.js           # Chat logic & API calls
│   └── style.css           # UI styling
├── templates/
│   └── index.html          # Chat interface (Jinja2 template)
├── ai_engine.py            # Core AI response generation
├── app.py                  # Flask entry point & route handlers
├── database.py             # DB models & connection handling
├── faq_data.py             # FAQ dataset & retrieval logic
├── intent_matcher.py       # Intent classification & matching
├── model_engine.py         # ML model loading & inference
├── nlp_engine.py           # NLP preprocessing (tokenization, etc.)
├── requirements.txt        # Python dependencies
├── .gitignore              # Git ignored files
└── README.md               # Project documentation
```

---

## ⚙️ How It Works

```
User Input  →  nlp_engine  →  intent_matcher  →  ai_engine  →  Response
                                    ↓
                               faq_data (fallback)
```

1. User sends a message via the web interface
2. `nlp_engine.py` preprocesses the text (tokenization, normalization)
3. `intent_matcher.py` classifies the intent using the trained model
4. `ai_engine.py` generates an appropriate response
5. If no confident intent match, `faq_data.py` searches for a relevant FAQ answer
6. Response is returned to the frontend and displayed in the chat

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- pip

### Installation

**1. Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/AI_CHATBOT.git
cd AI_CHATBOT
```

**2. Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Run the application**
```bash
python app.py
```

**5. Open your browser** and visit:
```
http://localhost:5000
```

---

## 📦 Dependencies

| Package | Version | Purpose |
|---|---|---|
| `Flask` | 3.1.3 | Web framework & REST API |
| `nltk` | 3.9.3 | NLP preprocessing & tokenization |
| `torch` | 2.10.0 | Deep learning model inference |
| `transformers` | 5.2.0 | Hugging Face pretrained models |

Install all at once:
```bash
pip install -r requirements.txt
```

---

## 🔧 Configuration

You can configure the following in `app.py`:

| Setting | Description | Default |
|---|---|---|
| `DEBUG` | Enable Flask debug mode | `True` |
| `PORT` | Port for the Flask server | `5000` |
| `DATABASE_URI` | Database connection string | `sqlite:///chatbot.db` |

---

## 🤝 Contributing

Contributions are welcome! Here's how:

1. Fork the repository
2. Create your feature branch
```bash
git checkout -b feature/my-feature
```
3. Commit your changes
```bash
git commit -m "Add my feature"
```
4. Push to the branch
```bash
git push origin feature/my-feature
```
5. Open a Pull Request


## 👤 Author

**Ankush Singh**
- GitHub: [ankush-singh0](https://github.com/ankush-singh0?tab=repositories)

---

> ⭐ If you found this project helpful, please give it a star!
