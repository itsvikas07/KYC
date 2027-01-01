import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
    timeout=30.0,
    max_retries=1
)


def generate_answer(question, system_prompt=None):

    messages = []

    if system_prompt is not None:

        messages.append({
            "role": "system",
            "content": system_prompt
        })

    messages.append({
        "role": "user",
        "content": question
    })

    response = client.chat.completions.create(
        model=os.getenv("GROQ_MODEL"),
        messages=messages
    )

    return response.choices[0].message.content