import os
from openai import OpenAI

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

response = client.chat.completions.create(
  model="gpt-4o",
  messages=[{"role": "user", "content": "Write a video script for Civil Billing Academy."}]
)

print(response.choices[0].message.content)
