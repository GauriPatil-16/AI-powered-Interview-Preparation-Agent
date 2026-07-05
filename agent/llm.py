import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables from the root .env file
load_dotenv()

def get_llm_client():
    """Initializes and returns the ChatGroq client."""
    return ChatGroq(
        groq_api_key=os.getenv("GROQ_API_KEY"),
        model_name="llama-3.3-70b-versatile",
        temperature=0.1
    )