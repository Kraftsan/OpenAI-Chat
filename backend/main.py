from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from chat import ask_gpt
import logging

logging.basicConfig(level=logging.INFO)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str
    history: list = []

ERROR_MESSAGES = {
    "OPENAI_AUTH_ERROR": {
        "status": 500,
        "message": "Ошибка авторизации OpenAI. Проверь API-ключ."
    },
    "OPENAI_REGION_BLOCKED": {
        "status": 403,
        "message": "OpenAI недоступен из вашего региона. Используйте VPN или сервер за границей."
    },
    "OPENAI_PERMISSION_DENIED": {
        "status": 403,
        "message": "Доступ к OpenAI запрещён."
    },
    "OPENAI_RATE_LIMIT": {
        "status": 429,
        "message": "Превышен лимит запросов. Попробуйте позже."
    },
    "OPENAI_BAD_REQUEST": {
        "status": 400,
        "message": "Некорректный запрос к OpenAI."
    },
    "OPENAI_CONNECTION_ERROR": {
        "status": 503,
        "message": "Не удалось соединиться с OpenAI. Проверьте интернет."
    },
    "OPENAI_SERVER_ERROR": {
        "status": 502,
        "message": "Ошибка на стороне OpenAI. Попробуйте позже."
    },
}

@app.post("/chat")
def chat_endpoint(req: ChatRequest):
    messages = [
        {"role": "system", "content": "Ты дружелюбный ассистент."},
        *req.history,
        {"role": "user", "content": req.message}
    ]

    try:
        answer = ask_gpt(messages)
        return {
            "answer": answer,
            "new_history": messages + [{"role": "assistant", "content": answer}]
        }

    except RuntimeError as e:
        error_code = str(e)
        error = ERROR_MESSAGES.get(error_code)

        logging.error(f"Chat error: {error_code}")

        if error:
            raise HTTPException(
                status_code=error["status"],
                detail=error["message"]
            )

        raise HTTPException(
            status_code=500,
            detail="Неизвестная ошибка сервера."
        )
