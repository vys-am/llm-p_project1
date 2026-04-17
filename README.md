# llm-p vysam FastAPI project_1

Cерверное приложение на FastAPI, предоставляющего защищённый API для взаимодействия с большой языковой моделью (LLM) через сервис OpenRouter

## Установка

### 1. Создайте виртуальное окружение:
```bash
uv venv
source .venv/bin/activate
```
### 2. Установите зависимости:
```
uv pip install -r <(uv pip compile pyproject.toml)
```
### 3. В .env и заполните переменные:
```OPENROUTER_API_KEY = тут введите ваш апи ключ. 
```
### 4. Запуск
```uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
## API Endpoints
```
- POST /auth/register - регистрация пользователя
- POST /auth/login - получение JWT токена
- GET /auth/me - профиль пользователя
- POST /chat - отправка сообщения LLM
- GET /chat/history - история сообщений
- DELETE /chat/history - очистка истории
- GET /health - проверка статуса
```
## Док
Документация Swagger UI доступна по адресу /docs
