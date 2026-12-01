FROM python:3.14

WORKDIR /usr/

COPY requirements.txt ./

RUN pip install --no-cache-dir -r requirements.txt

COPY src src

CMD ["fastapi", "dev", "--host", "0.0.0.0", "--port", "8000", "/usr/src/app.py"]
