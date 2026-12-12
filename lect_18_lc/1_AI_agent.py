from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_core.tools import tool
import requests
from dotenv import load_dotenv
from langchain_community.tools import DuckDuckGoSearchRun

load_dotenv()

search_tool = DuckDuckGoSearchRun()
result = search_tool.invoke('top news in india today')
print(result)

llm = ChatGoogleGenerativeAI(
  model="gemini-3.5-flash-lite",
)