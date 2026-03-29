import os
import dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
dotenv.load_dotenv()


llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite-preview",  # or 3.1 flash lite preview if enabled
    temperature=0
)



#response = llm.invoke("What is the capital of France?")
#print(response.content)