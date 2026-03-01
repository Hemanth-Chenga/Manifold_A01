import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage,HumanMessage
from google.genai import types
from google import genai

# Load environment variables from .env file
load_dotenv()

# Retrieve the API key
api_key = os.getenv("GOOGLE_API_KEY")
print(os.getenv('GOOGLE_API_KEY'))

##############





# Initialize the LLM model
llm = genai.Client(api_key=api_key)

# Example usage
response1 = llm.models.generate_content(model="gemini-2.5-flash",
    contents="Explain how medical insurance claims are processed.")



resp1 = llm.models.generate_content(model="gemini-2.5-flash",
        contents="We are building an AI system for processing medical insurance claims.")

resp2 = llm.models.generate_content(model="gemini-2.5-flash",
            contents="What are the main risks in this system?")



# 2. Map the SystemMessage to the system_instruction config
config = types.GeneraiteContentConfig(
    system_instruction="You are a senior AI architect reviewing production systems."
)

# 3. Map the HumanMessages to a list of contents
messages = [
    "We are building an AI system for processing medical insurance claims.",
    "What are the main risks in this system?"
]

# 4. Execute the request
response = llm.models.generate_content(
    model="gemini-2.5-flash",
    contents=messages,
    config=config
)
print('*'*20)

print(response.text)