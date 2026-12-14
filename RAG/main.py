from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()


model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash"
)

loader = PyPDFLoader(
    file_path = "story.pdf"
)

docs = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size = 1000,
    chunk_overlap = 100
)

texts = splitter.split_documents(docs)

embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-2-preview",
    output_dimensionality=1024
    )

vectors = embeddings.embed_documents(
    [doc.page_content for doc in texts]
)

print(vectors)

# prompt = ChatPromptTemplate.from_messages(
#     [
#         (
#             "system", 
#             """You are a helpful AI assistant.

#             Use ONLY the provided context to answer the question.

#             If the answer is not present in the context,
#             say: "I could not find the answer in the document."
#             """
#         ),
#         (
#             "human",
#             """
#             {data}
#             """
#         )
#     ]
# )

# final_prompt = prompt.invoke({
#         "data": docs
#     })
# response = model.invoke(final_prompt)

# print(response.content[0]["text"])