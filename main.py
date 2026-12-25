import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api = os.getenv("GEMINI_API_KEY")

Client = genai.Client(api_key="AQ.************************************")

res = Client.models.generate_content( model="gemini-3.6-flash" , contents="Explain Hello world code in java" )

print(res.text)