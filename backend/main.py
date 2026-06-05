from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from fastapi import HTTPException
from ollama import chat
from duckduckgo_search import DDGS

app = FastAPI()

memory = [
    {
        "role": "system",
        "content": """
        You are VJ AI.

        Helpful AI assistant.

        Use internet search results when provided.
        """
    }
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {
        "message": "VJ AI Running"
    }

@app.post("/chat")
def chat_endpoint(req: ChatRequest):

    try:

        query = req.message

        # Live internet search
        if any(word in query.lower() for word in [
            "today",
            "latest",
            "current",
            "news",
            "weather",
            "date",
            "year"
        ]):

            with DDGS() as ddgs:

                results = list(
                    ddgs.text(
                        query,
                        max_results=5
                    )
                )

            search_text = "\n".join(
                [
                    f"{r['title']}\n{r['body']}"
                    for r in results
                ]
            )

            prompt = f"""
            Use these search results.

            {search_text}

            User Question:
            {query}
            """

            response = chat(
                model="llama3",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            return {
                "response":
                response["message"]["content"]
            }

        # Normal memory chat

        memory.append(
            {
                "role": "user",
                "content": query
            }
        )

        response = chat(
            model="llama3",
            messages=memory
        )

        answer = response["message"]["content"]

        memory.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        return {
            "response": answer
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

@app.post("/clear")
def clear_memory():

    global memory

    memory = [
        {
            "role": "system",
            "content": "You are VJ AI."
        }
    ]

    return {
        "message": "Memory Cleared"
    }

@app.get("/test-search")
def test_search():

    with DDGS() as ddgs:
        results = list(
            ddgs.text(
                "current chief minister of karnataka 2025",
                max_results=10
            )
        )

    return {
        "results": results
    }