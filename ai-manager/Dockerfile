FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 DB_PATH=/data/urban-ai.sqlite3
WORKDIR /srv
COPY app ./app
RUN mkdir -p /data
EXPOSE 8080
CMD ["python", "-m", "app.server"]
