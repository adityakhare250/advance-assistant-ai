from dotenv import load_dotenv
import os
from groq import Groq

# Load .env file
load_dotenv()

# Read API key
api_key = os.getenv("GROQ_API_KEY")

# Create client
client = Groq(api_key=api_key)

chat_completion = client.chat.completions.create(
    messages=[
        {
            "role": "user",
            "content": "Hello Jarvis",
        }
    ],
   model="llama-3.1-8b-instant",
)

print(chat_completion.choices[0].message.content)