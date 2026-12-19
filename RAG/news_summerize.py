from dotenv import load_dotenv
load_dotenv()

from langchain_tavily import TavilySearch
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from datetime import date


search_tool = TavilySearch(
    max_results = 5
)

llm = ChatGoogleGenerativeAI(
    model = "gemini-3.6-flash"
)

prompt = ChatPromptTemplate.from_template(
    """
    You are a helpful assistant summarize the following news into clear bullet points
    {news}
    """
)


chain = prompt | llm | StrOutputParser()

today = date.today().strftime("%B %d, %Y")
query = f"India vs Sri Lanka ODI live score {today}"

search_data = search_tool.run(query)

result = chain.invoke({"news": search_data["results"]})

print(result)