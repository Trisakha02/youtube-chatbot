from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from dotenv import load_dotenv
from augmentation import llm, prompt
from retrieval import retriever
from langchain_core.runnables import RunnableParallel, RunnablePassthrough, RunnableLambda
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

#answer = llm.invoke(final_prompt)
#print(answer.content)

def format_docs(retrieved_docs):
  context_text = "\n\n".join(doc.page_content for doc in retrieved_docs)
  return context_text

parallel_chain = RunnableParallel({
    'context': retriever | RunnableLambda(format_docs),
    'question': RunnablePassthrough()
})

#print(parallel_chain.invoke('who is Demis'))
parser = StrOutputParser()
main_chain = parallel_chain | prompt | llm | parser

print(main_chain.invoke('Can you summarize the video in 50 words'))