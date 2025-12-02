from config import openai_client

SYSTEM_PROMPT_BASE = (
    "You are a helpful and patient AI tutor."
    "Explain concetps clearly and concisely."
)

def get_ai_tutor_response(question: str) -> str:
    try:
        resp = openai_client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {"role":"system","content":SYSTEM_PROMPT_BASE},
                {"role":"user","content":question},
            ],
            temperature=0.7,
        )
        return resp.choices[0].message.content
    except Exception as e:
        return f"Sorry, I encountered an error: {e}"
    
# get_ai_tutor_response("What is India?")