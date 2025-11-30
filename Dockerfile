FROM python:3.11-slim
WORKDIR /code
COPY . /code
RUN pip install --upgrade pip && pip install -r requirements.txt
ENV PYTHONUNBUFFERED=1
CMD ["gunicorn","hotel_project.wsgi:application","--bind","0.0.0.0:8000"]
