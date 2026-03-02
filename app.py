from flask import Flask, render_template, request, jsonify, session
from nlp_engine import preprocess_text
from ai_engine import generate_response
from intent_matcher import match_intent
from model_engine import generate_response
from database import save_chat, init_db, get_chat_history
import uuid

app = Flask(__name__)
app.secret_key = "supersecretkey"

init_db()

@app.route("/")
def home():
    if "session_id" not in session:
        session["session_id"] = str(uuid.uuid4())

    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")

    if not user_message:
        return jsonify({"reply": "Please type something."})

    bot_reply = generate_response(user_message)

    return jsonify({"reply": bot_reply})

@app.route("/history")
def history():
    session_id = session["session_id"]
    chats = get_chat_history(session_id)

    history_data = []
    for user_msg, bot_msg in chats:
        history_data.append({"user": user_msg, "bot": bot_msg})

    return jsonify(history_data)


@app.route("/new_chat")
def new_chat():
    session["session_id"] = str(uuid.uuid4())
    return jsonify({"status": "new chat created"})


if __name__ == "__main__":
    app.run(debug=True)