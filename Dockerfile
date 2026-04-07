FROM python:3.11
WORKDIR /myapp
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "maain:app", "--host", "0.0.0.0", "--port", "8000"]