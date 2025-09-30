    # Используйте базовый образ Python
    FROM python:3.11-slim

    # Установите рабочую директорию
    WORKDIR /int_tg_bot

    # Скопируйте код вашего приложения (если есть)
    # COPY . /int_tg_bot

    # Установите зависимости (если есть)
    # RUN pip install -r requirements.txt

    # Укажите команду для запуска вашего приложения
    CMD ["python", "-m", "http.server", "8000"]