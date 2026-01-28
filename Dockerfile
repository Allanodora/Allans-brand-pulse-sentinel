FROM python:3.11-slim

# Professional metadata for 2026 hiring
LABEL maintainer="Allan"
LABEL project="Allan Automated: Brand Pulse Sentinel"

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip &&     pip install --no-cache-dir praw pydantic pandas python-dotenv transformers torch mlflow scikit-learn
COPY . .
ENV PYTHONPATH=/app
CMD ["python", "main.py"]
