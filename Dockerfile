FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ app/
COPY data/ data/
COPY scripts/ scripts/
COPY student_private.pem .

RUN apt-get update && apt-get install -y cron && rm -rf /var/lib/apt/lists/*

RUN echo "0 0 * * * python /app/scripts/rotate_seed.py" > /etc/cron.d/seed-cron
RUN chmod 0644 /etc/cron.d/seed-cron
RUN crontab /etc/cron.d/seed-cron

EXPOSE 8000

CMD cron && uvicorn app.main:app --host 0.0.0.0 --port 8000
