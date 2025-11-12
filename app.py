from flask import Flask, render_template, request, jsonify
import os
from datetime import datetime

# Used AI: OpenAI GPT-3.5-turbo via openai python client (if OPENAI_API_KEY is set).
# AI tools were used to help design prompts and early drafts; all final logic and edits by author.
# Citation note: any code/text generated with external AI was reviewed and edited by the author.

app = Flask(__name__)

OPENAI_KEY = os.getenv("OPENAI_API_KEY")
USE_OPENAI = bool(OPENAI_KEY)

# Lightweight moderation: block obviously harmful keywords
BLOCKED_KEYWORDS = {"suicide", "self-harm", "bomb", "illegal", "harm"}

def contains_blocked(text):
    t = text.lower()
    return any(k in t for k in BLOCKED_KEYWORDS)

# Sample local persona responses (fallback when no API key)
LOCAL_RESPONSES = [
    "Thanks for sharing — I hear you. Sometimes it helps just to talk. What's on your mind?",
    "That sounds like it's been weighing on you. Take a moment. You're stronger than you think.",
    "I'm listening. Tell me more, if you'd like.",
    "You know, connecting with someone you trust can really help. How are you feeling right now?",
    "It's okay to feel this way. Have you thought about reaching out to a friend or family member?",
    "I'm here. What's the hardest part of this for you?",
    "Remember, small steps count. What's one thing you could do today that might help?",
    "You're not alone in feeling this way. Would it help to talk more about it?"
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json() or {}
    message = data.get("message", "").strip()
    
    if not message:
        return jsonify({"error": "no message provided"}), 400

    # Check for blocked content
    if contains_blocked(message):
        return jsonify({
            "reply": "I'm concerned about what you've said. If you're in danger or having thoughts of self-harm, please contact emergency services or a crisis helpline: 📞 988 (US) or your local equivalent."
        })

    # If OpenAI key available, call the API; otherwise use local fallback
    if USE_OPENAI:
        try:
            import openai
            openai.api_key = OPENAI_KEY
            prompt = [
                {"role": "system", "content": (
                    "You are 'Saudade', a gentle, encouraging digital friend. "
                    "Saudade is a Portuguese word for a deep emotional state of nostalgic longing. "
                    "Keep replies supportive, brief (max 150 words), warm, and non-clinical. "
                    "Encourage connecting with real people when appropriate. "
                    "Avoid medical or legal advice. Be human and empathetic."
                )},
                {"role": "user", "content": message}
            ]
            resp = openai.ChatCompletion.create(
                model="gpt-3.5-turbo", 
                messages=prompt, 
                max_tokens=200,
                temperature=0.7
            )
            reply = resp.choices[0].message.content.strip()
        except Exception as e:
            reply = "Sorry, I'm having trouble connecting right now. Try again in a moment, or just know that I'm thinking of you."
    else:
        # Local fallback: pick a response from our persona
        import random
        reply = random.choice(LOCAL_RESPONSES)

    return jsonify({"reply": reply})

@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "time": datetime.now().isoformat()})

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)