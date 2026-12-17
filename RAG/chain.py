#embedding
#vectorestore
#retriever
#prompt template
#query + retriever
#context
#final prompt

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.vectorstores import Chroma
from langchain_core.runnables import RunnableParallel, RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

embedding_model = GoogleGenerativeAIEmbeddings(
    model = "gemini-embedding-2-preview"
)

vectorstore = Chroma(
    persist_directory="chroma_db",
    embedding_function=embedding_model
)

retriever = vectorstore.as_retriever(
    search_type = "mmr",
        search_kwargs = {
            "k": 4,
            "fetch_k": 10,
            "lambda_mult": 0.5
        }
)

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """You are a helpful AI assistant.

            Use ONLY the provided context to answer the question.

            If the answer is not present in the context,
            say: "I could not find the answer in the document."
            """
        ),
        (
            "human",
            """Context:
            {context}

            Question:
            {question}
            """
        )
    ]
)

llm = ChatGoogleGenerativeAI(
    model = "gemini-3.5-flash"
)

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

chain = (
    RunnableParallel({
        "context": retriever | format_docs,
        "question": RunnablePassthrough(),
    })
    | prompt
    | llm
    | StrOutputParser()
)

print("Rag system created ")

print("press 0 to exit ")

while True:
    query = input("You: ")
    if query == "0":
        break

    result = chain.invoke(query)

    print(result)