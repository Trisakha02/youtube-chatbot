from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()
from text_splitter import vector_store

retriever = vector_store.as_retriever(search_type="similarity", search_kwargs={"k": 4})
#print(retriever)

#print(retriever.invoke('What is deepmind'))