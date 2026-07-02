FROM python:3.11-slim
WORKDIR /app
COPY backend/requirements.txt ./backend/
RUN pip install -r backend/requirements.txt
COPY backend ./backend
COPY frontend ./frontend
COPY tests ./tests
WORKDIR /app/backend
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
