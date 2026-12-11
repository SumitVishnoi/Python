from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders import PyPDFLoader

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash"
)

loader = PyPDFLoader(
    file_path = "story.pdf"
)

docs = loader.load()

print(docs[0].page_content)
# response = model.invoke("hello")

# print(response.content[0]["text"])