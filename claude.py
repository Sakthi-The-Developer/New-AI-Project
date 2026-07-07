import os
from dotenv import load_dotenv
import anthropic

# Load .env file
load_dotenv()

# Read API key
api_key = os.getenv("CLAUDE_API_KEY")

# Create Claude client
client = anthropic.Anthropic(api_key=api_key)

# Send a test message
response = client.messages.create(
    model="claude-opus-4-8",
    max_tokens=200,
    messages=[
        {
            "role": "user",
            "content": "Hello! Please introduce yourself in one sentence."
        }
    ]
)

print(response.content[0].text)