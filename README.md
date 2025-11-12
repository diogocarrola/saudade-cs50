# Saudade

#### Video Demo: <URL_GOES_HERE>

#### Description:

Saudade is a gentle, AI-powered digital companion designed for moments when you need to talk but might not have someone immediately available. The name "Saudade" comes from Portuguese and describes a deep emotional state of nostalgic longing — a perfect name for a friend who understands that sometimes connection takes time.

This project demonstrates a minimal but functional chatbot built with Flask, featuring OpenAI GPT-3.5 integration for intelligent responses, a clean and modern web interface, and a local fallback persona when no API key is configured. The app prioritizes safety with basic content moderation and always encourages real human connection.

## Features (MVP)

- **Web-based chat interface** — single-page app (no refresh needed)
- **/api/chat endpoint** — forwards messages to OpenAI or uses local fallback responses
- **AI-powered persona** — Saudade responds with warmth and encouragement
- **Basic safety moderation** — blocks obviously harmful keywords
- **No database required** — stateless demo; conversation history not persisted
- **Local fallback mode** — works without an API key using pre-written responses
- **Responsive design** — works on mobile and desktop

## Tech Stack

- **Backend:** Flask (Python)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **Optional AI:** OpenAI GPT-3.5-turbo API
- **Storage:** None (MVP is stateless)

## How to Run (Linux)

### 1. Clone and enter the directory
```bash
cd /path/to/saudade-cs50
```

### 2. Create a virtual environment (optional but recommended)
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. (Optional) Set up OpenAI API key
```bash
export OPENAI_API_KEY="sk-your-key-here"
```
If you skip this, Saudade will use local fallback responses.

### 5. Run the app
```bash
export FLASK_APP=app.py
flask run --host=0.0.0.0 --port=5000
```

### 6. Open in browser
Navigate to `http://localhost:5000`

## Project Files

- **app.py** — Flask application, /api/chat endpoint logic, moderation, OpenAI integration
- **templates/index.html** — single-page chat UI
- **static/app.js** — JavaScript event handling and fetch logic
- **static/style.css** — modern, gradient-based styles
- **requirements.txt** — Python dependencies
- **.gitignore** — Git ignore rules

## AI Usage & Citation

This project integrates OpenAI's GPT-3.5-turbo API to generate Saudade's responses. The system prompt was designed by the author to create a warm, encouraging persona.

**Citation:** AI-assisted content (early prompt design, UI text suggestions) was used to accelerate development. All code and final text were reviewed and edited by the author.

## Design Decisions

1. **No Database (MVP)** — Conversations are stateless to keep the MVP simple. Future versions can add SQLite persistence.
2. **Local Fallback** — If no API key is provided, Saudade uses a curated list of supportive responses, so the app is always usable.
3. **Simple Moderation** — Keyword-based blocking is lightweight and transparent; future versions could use OpenAI's moderation API.
4. **Gradient UI** — Purple gradient was chosen to evoke calm and reflection.
5. **No User Accounts (MVP)** — Session-based context can be added later.

## Safety & Disclaimer

Saudade is a friendly chatbot and **not a replacement for professional mental health support**. If you or someone you know is in crisis:

- **US:** Call 988 (Suicide & Crisis Lifeline)
- **International:** Find support at [findahelpline.com](https://findahelpline.com)

## Known Limitations & Future Work

**Limitations:**
- No conversation history (stateless)
- No user accounts or authentication
- Keyword-based moderation is basic

**Future features:**
- SQLite persistence for conversation history
- User auth and session management
- Voice input/output
- Sentiment analysis to adapt tone
- Monthly video montage builder (stretch goal)
- Mobile app (PWA or native)

## Contributing

This is a CS50 final project. For feedback or suggestions, open an issue.

## License

MIT (or your choice)