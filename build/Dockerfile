FROM python:3.12.6-slim-buster

COPY . .

RUN chmod +x /app/run.py
RUN pip install -r /requirements.txt

ENV FLASK_ENV=development
# This needs to match config
EXPOSE 8000

ENTRYPOINT ["gunicorn", "--bind", "8000", "wsgi:app"]

