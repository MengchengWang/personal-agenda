FROM python:3.12-slim
WORKDIR /app
COPY requirements.lock .
RUN python -m pip install --no-cache-dir -r requirements.lock
COPY agenda/ agenda/
USER 10001:10001
EXPOSE 8000
CMD ["python", "-m", "uvicorn", "agenda.api:app", "--host", "0.0.0.0", "--port", "8000"]
