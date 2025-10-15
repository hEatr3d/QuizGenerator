FROM python:3.9-slim

WORKDIR /PythonProject3

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "src/core/__main__:src/core/__main__"]