from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import sqlite3

model_name = "google/flan-t5-base"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

DATABASE = "chatbot.db"

def get_recent_conversation(limit=4):
    conn = sqlite3.connect(DATABASE)
    cur = conn.cursor()
    cur.execute(
        "SELECT user_message, bot_reply FROM chat_history ORDER BY id DESC LIMIT ?",
        (limit,)
    )
    rows = cur.fetchall()
    conn.close()

    conversation = ""
    for user, bot in reversed(rows):
        conversation += f"User: {user}\nAssistant: {bot}\n"

    return conversation


def generate_response(user_input):

    previous_context = get_recent_conversation()

    prompt = f"""
You are an advanced AI Smart Inventory Management Assistant.

You must:
- Give detailed explanations
- Use headings
- Use bullet points where helpful
- Sound professional like ChatGPT
- If question is about inventory, give practical business examples

Previous Conversation:
{previous_context}

Current User Question:
{user_input}

Answer:
"""

    inputs = tokenizer(prompt, return_tensors="pt", truncation=True)

    outputs = model.generate(
        inputs.input_ids,
        max_length=400,
        min_length=120,
        temperature=0.7,
        top_p=0.9,
        do_sample=True
    )

    response = tokenizer.decode(outputs[0], skip_special_tokens=True)

    return response