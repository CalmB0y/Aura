FROM python:3.10-slim

# Рабочая директория внутри контейнера
WORKDIR /app

# Скопируем requirements.txt и установим зависимости
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Копируем весь проект внутрь контейнера
COPY ./app /app

# Запускаем uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
