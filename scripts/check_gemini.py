"""Manual Gemini integration check. Requires GOOGLE_API_KEY; not a unit test."""
import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    
)

response = model.invoke(
    "Explain Retrieval-Augmented Generation in two sentences."
)

print("Gemini Response:")
print(response.text)