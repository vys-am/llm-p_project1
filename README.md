# llm-p vysam FastAPI project_1

Cерверное приложение на FastAPI, предоставляющего защищённый API для взаимодействия с большой языковой моделью (LLM) через сервис OpenRouter

## Установка

### 1. Установите uv и создайте виртуальное окружение:
```bash
pip install uv
uv init 
uv venv
source .venv/bin/activate # MacOS/Linux
.venv\Scripts\activate.bat # Windows
```
### 2. Установите зависимости:
```bash
uv pip install -r <(uv pip compile pyproject.toml)
```
### 3. Получение API-ключа: 
Теперь вам необходимо зарегистрироваться на платформе [OpenRouter](https://openrouter.ai/) и получить API-ключ.
### 4. Установка API-ключа: 
Сначала переименуйте файл .env.example в .env
Для этого можете использовать следующую команду:
```bash
mv .env.example .env
```
Затем измените строку с API
```
OPENROUTER_API_KEY = тут введите ваш апи ключ. 
```
### 5. Запуск программы:
Теперь вы можете запустить программу:
```bash
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
### 6. Интерфейс Swagger:
После запуска приложения [ссылке](http://localhost:8000/docs) вы должны увидеть интерфейс Swagger.
В этом интерфейсе доступна документация всех реализованных эндпоинтов и возможность их тестирования.

## API Endpoints:
```
- POST /auth/register - регистрация пользователя
- POST /auth/login - получение JWT токена
- GET /auth/me - профиль пользователя
- POST /chat - отправка сообщения LLM
- GET /chat/history - история сообщений
- DELETE /chat/history - очистка истории
- GET /health - проверка статуса
```
## Дисклеймер
После запуска программы в терминале вы можете увидеть ошибки 404: 
```bash
INFO:     127.0.0.1:59834 - "GET /apple-touch-icon-precomposed.png HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:59835 - "GET /apple-touch-icon.png HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:59836 - "GET /favicon.ico HTTP/1.1" 404 Not Found
```
Это связано с проблемой отсутствия иконок для браузера (favicon).
Это НЕ мешает работе программы. 

# Скриншоты работы программы
## ruff check
![ruff_check1](images_to_readme/1_ruff_check.png)
![ruff_check2]("images_to_readme/1_ruff_check.png")
![ruff check3]("images_to_readme/1_ruff_check.png")
## Результат запуска программы 
![uv run](images_to_readme/2. uv application start.png)
## Внешний вид Swagger
![swagger](images_to_readme/3. Внешний вид swagger.png)

## POST /auth/register - регистрация пользователя
![POST /auth/register](images_to_readme/4. auth register.png)

## POST /auth/login - получение JWT токена
![POST /auth/login](images_to_readme/5. auth login.png)

## Авторизация в сваггере
![auth_swagger_1](images_to_readme/6. авторизация1.png)
![auth_swagger_2](images_to_readme/7. авторизация2.png)

## GET /auth/me - профиль пользователя
![GET /auth/me](images_to_readme/8. auth me.png)

## POST /chat - отправка сообщения LLM
![POST /chat](images_to_readme/9. chat me.png)

## GET /chat/history - смотрим историю сообщений
![GET /chat/history](images_to_readme/10. check history.png)

## DELETE /chat/history - удаляем историю сообщений
![DELETE /chat/history](images_to_readme/11. del history1.png)

## Смотрим на историю ПОСЛЕ удаления истории
![GET /chat/history2](images_to_readme/12. del history2.png)

## GET /health - проверяем статус
![GET /health](images_to_readme/13. check health.png)
