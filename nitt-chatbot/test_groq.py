import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    groq_api_key=api_key
)

response = llm.invoke("Say hello. I am testing my NITT chatbot setup.")

print(response.content)
