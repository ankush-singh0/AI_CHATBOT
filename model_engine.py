from transformers import T5Tokenizer, T5ForConditionalGeneration
import torch

model_name = "google/flan-t5-base"

tokenizer = T5Tokenizer.from_pretrained(model_name)
model = T5ForConditionalGeneration.from_pretrained(model_name)

def generate_response(user_input):

    prompt = f"""
    You are a professional AI assistant.
    Provide a clear, structured, and accurate explanation.
    Question: {user_input}
    Answer:
    """

    inputs = tokenizer(prompt, return_tensors="pt", truncation=True)

    outputs = model.generate(
        **inputs,
        max_new_tokens=150,
        temperature=0.2,   # lower = more stable
        do_sample=False    # deterministic
    )

    response = tokenizer.decode(outputs[0], skip_special_tokens=True)

    return response