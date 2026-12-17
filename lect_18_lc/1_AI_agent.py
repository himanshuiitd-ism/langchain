from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_core.tools import tool
import requests
from dotenv import load_dotenv
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_classic.agents import create_react_agent, AgentExecutor
from langsmith import Client

load_dotenv()

search_tool = DuckDuckGoSearchRun()

llm = ChatGoogleGenerativeAI(
  model="gemini-3.5-flash-lite",
)

client = Client()

prompt = client.pull_prompt("hwchase17/react",dangerously_pull_public_prompt=True) #hwchase17 is username of that person who made this react (reasoning and acting) prompt

agent = create_react_agent( #ye sochne ka kaam krta hai
  llm = llm,
  tools = [search_tool],
  prompt = prompt
)

agent_executor = AgentExecutor(
  agent = agent,
  tools = [search_tool],
  verbose = True
)

response = agent_executor.invoke({"input":"give a detailed review on taste of pink dragon fruit"})

print(response["output"])