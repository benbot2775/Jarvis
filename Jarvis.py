import os
import json
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.dirname(__file__)
MEMORY_PATH = os.path.join(BASE_DIR, "memory.md")
CLAUDE_MD = os.path.join(BASE_DIR, "CLAUDE.md")
CONVO_PATH = os.path.join(BASE_DIR, "conversation_history.json")

with open(MEMORY_PATH, "r", encoding="utf-8") as f:
    memory = f.read()

with open(CLAUDE_MD, "r", encoding="utf-8") as f:
    system_prompt = f.read()

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
GENAI_API_KEY = os.getenv("GENAI_API_KEY")

def load_history():
    if os.path.exists(CONVO_PATH):
        try:
            with open(CONVO_PATH, "r", encoding="utf-8") as fh:
                return json.load(fh)
        except Exception:
            return []
    return []

def save_history(history):
    with open(CONVO_PATH, "w", encoding="utf-8") as fh:
        json.dump(history, fh, indent=2, ensure_ascii=False)

history = load_history()

print("Jarvis online. Type 'quit' to exit. (Anthropic available: {} )".format(bool(ANTHROPIC_API_KEY)))

while True:
    user = input("\nYou: ")

    if user.lower() == "quit":
        break

    # Append user message to history for local persistence
    history.append({"role": "user", "text": user})

    reply_text = None

    if ANTHROPIC_API_KEY:
        try:
            from anthropic import Anthropic, HUMAN_PROMPT, AI_PROMPT

            client = Anthropic(api_key=ANTHROPIC_API_KEY)
            prompt = f"{system_prompt}\n\nMemory:\n{memory}\n\n{HUMAN_PROMPT} {user} {AI_PROMPT}"
            resp = client.completions.create(model="claude-2.1", prompt=prompt, max_tokens=500)
            # response may be dict-like or object
            reply_text = getattr(resp, "completion", None) or (resp.get("completion") if isinstance(resp, dict) else None)
        except Exception as e:
            reply_text = f"(Anthropic error: {e})"

    else:
        try:
            from google import genai
            client = genai.Client(api_key=GENAI_API_KEY)
            full_prompt = f"You are Jarvis.\n\nSystem:\n{system_prompt}\n\nMemory:\n{memory}\n\nUser:\n{user}"
            response = client.models.generate_content(model="models/gemini-2.5-flash", contents=full_prompt)
            reply_text = getattr(response, "text", None) or str(response)
        except Exception as e:
            reply_text = f"(GenAI/Google error: {e})"

    if reply_text is None:
        reply_text = "(No response generated)"

    print("\nJarvis:", reply_text)

    history.append({"role": "assistant", "text": reply_text})
    save_history(history)