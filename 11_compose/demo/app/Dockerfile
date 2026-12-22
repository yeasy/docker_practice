FROM python:3.14-slim
COPY . /code
WORKDIR /code
RUN pip install redis flask
CMD ["python", "app.py"]
