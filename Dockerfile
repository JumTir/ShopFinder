FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Команда для запуска бота (замените bot.py на ваш файл)
CMD ["python", "ShopFinder_bot.py"]