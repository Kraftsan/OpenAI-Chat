# OpenAI Chat Web (FastAPI + Frontend)

Проект реализует веб-чат с использованием OpenAI ChatGPT.  
Backend написан на Python (FastAPI), frontend — на чистом HTML+JS.  

**Особенности:**
- Backend безопасно использует API-ключ через переменные окружения (`OPENAI_API_KEY`)
- Обработка всех возможных ошибок OpenAI (регион, лимит, авторизация и т.д.)
- Frontend получает ответы через fetch и отображает ошибки пользователю
- Лёгкая структура для локальной разработки и деплоя на VPS

---

## 📦 Структура проекта
``````
openAiChat/
├── backend/
│ ├── main.py # FastAPI сервер
│ ├── chat.py # Работа с OpenAI
│ └── check_key.py # Проверка переменной окружения
├── frontend/
│ └── index.html # Веб-интерфейс
├── README.md
└── requirements.txt

``````
---

## ⚙️ Установка и запуск

### 1. Установить зависимости

```bash
pip install -r requirements.txt
```

### 2. Установить переменную окружения OpenAI API Key
Windows (PyCharm):

Run → Edit Configurations → Environment Variables:

```
OPENAI_API_KEY=sk-ВАШ_КЛЮЧ
```

### 3. Проверка ключа
```
python backend/check_key.py
```
### 4. Запуск сервера
Через PyCharm Run Configuration:

Script path: -m

Parameters: uvicorn backend.main:app --reload

Working directory: <путь к openAiChat>

Environment variables: OPENAI_API_KEY=sk-...

Interpreter: виртуальное окружение .venv

Или через терминал:
```
python -m uvicorn backend.main:app --reload
```

### 5. Запуск фронтенда

Открой frontend/index.html в браузере.
