FROM python:3.11-slim

WORKDIR /app

# Copiar requirements.txt e pasta bot
COPY bot/requirements.txt /app/
COPY bot /app/bot

# Adicionar /app ao PYTHONPATH
ENV PYTHONPATH=/app

RUN pip install --upgrade pip
RUN pip install -r requirements.txt

CMD ["python", "-m", "bot.main"]
