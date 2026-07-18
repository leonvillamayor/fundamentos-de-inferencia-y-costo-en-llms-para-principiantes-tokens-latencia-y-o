# Ejemplo típico de conteo
from openai import OpenAI
client = OpenAI()

# "Hola, ¿cuántos tokens tiene esto?" → ~9 tokens
resp = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[{"role": "user", "content": "Hola, ¿cuántos tokens tiene esto?"}]
)
print(resp.usage)  # prompt_tokens, completion_tokens, total_tokens