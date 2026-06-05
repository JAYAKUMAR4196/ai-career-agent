from dotenv import load_dotenv
import os

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.7
)

def interview_agent(query):

    prompt = f"""
    Act as a Technical Interviewer.

    Ask questions and evaluate answers.

    User:
    {query}
    """

    result = llm.invoke(prompt)

    return result.content