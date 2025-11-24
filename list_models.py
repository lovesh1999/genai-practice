"""List available Gemini models."""
from google import genai

client = genai.Client()

print("Available models:")
for model in client.models.list():
    print(f"- {model.name}")
