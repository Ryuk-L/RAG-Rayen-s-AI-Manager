# llm.py
from groq import Groq
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()
print("Environment variables loaded successfully.")

# Create Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_answer(prompt):

    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7,
        max_tokens=1024
    )

    return completion.choices[0].message.content