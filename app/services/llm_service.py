from transformers import pipeline

generator = pipeline("text-generation", model="gpt2")

def load_prompt():
    with open("app/prompts/system_prompt.txt", "r") as f:
        return f.read()

SYSTEM_PROMPT = load_prompt()

def generate_response(user_msg):
    prompt = SYSTEM_PROMPT + f"\nUser: {user_msg}\nAssistant:"

    result = generator(prompt, max_length=150, num_return_sequences=1)
    text = result[0]["generated_text"]

    # Extract only assistant response
    return text.split("Assistant:")[-1].strip()
