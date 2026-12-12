from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from dotenv import load_dotenv
from youtube_transcript_api import YouTubeTranscriptApi
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableParallel, RunnablePassthrough, RunnableLambda

load_dotenv()

video_id = "psLc-46GqY0"
try:
  ytt_api = YouTubeTranscriptApi()
  transcript_list = ytt_api.fetch(video_id)
  full_text = " ".join(snippet.text for snippet in transcript_list)
  # print(full_text)
except Exception as e :
  print(f"Error : {e}")

splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap = 200)
chunks = splitter.create_documents([full_text])

# 1. Initialize the Gemini embedding model
embedding = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

# 2. Generate embeddings for the chunks and store them in FAISS


# Run this below 2 lines first then the below that one wala , in 1st run 
# vector_store = FAISS.load_local(
#     "faiss_yt_index",
#     embedding,
#     allow_dangerous_deserialization=True,
# )
# isko comment me rakhna 


# vector_store = FAISS.from_documents(chunks, embedding)

# vector_store.save_local("faiss_yt_index")


vector_store = FAISS.load_local(
    "faiss_yt_index",
    embedding,
    allow_dangerous_deserialization=True,
)
doc_ids = list(vector_store.index_to_docstore_id)
# print(doc_ids)

retriever = vector_store.as_retriever(search_type="similarity", search_kwargs={"k": 4})


question = "Is there anything mentioned about RAG ?"
retrieved = retriever.invoke(question)

def formate_docs(retrived):
  context_text = "\n\n".join(ret.page_content for ret in retrieved)
  return context_text

model = ChatGoogleGenerativeAI(
  model="gemini-3.5-flash-lite",
)

prompt = PromptTemplate(
  template="""
You are a helpful assistant.
Answer only from the provided context.
If the context is insufficient, just say you don't know.

{context}
Question: {question}
""",
input_variables=['context','question']
)


final_prompt = prompt.invoke({"context":context, "question": question})

final_ans = model.invoke(final_prompt)

text = "".join(block["text"] for block in final_ans.content if block.get("type") == "text")
print(text)