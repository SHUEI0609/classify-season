FROM python:3.9

WORKDIR /code

COPY ./requirements.txt /code/requirements.txt

RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

COPY . /code

# Set permission for model files if necessary (usually fine as is)
# RUN chmod -R 777 /code/

CMD ["python", "app.py"]
