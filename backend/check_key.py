import os

key = os.getenv("OPENAI_API_KEY")

if key:
    print("✅ Ключ найден:", key[:10] + "...")
else:
    print("❌ Ключ НЕ найден")