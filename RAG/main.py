from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash"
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
            """
            {data}
            """
        )
    ]
)

loader = PyPDFLoader(
    file_path = "story.pdf"
)

docs = loader.load()

final_prompt = prompt.invoke({
        "data": docs
    })
response = model.invoke(final_prompt)

print(response.content[0]["text"])