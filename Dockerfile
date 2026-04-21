FROM python:3.10
ARG DIR=/code

WORKDIR $DIR

COPY requirements.txt ./

RUN apt-get update && \
    apt-get install -y nano gettext && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/* && \
    pip install --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8050

RUN pip install uwsgi

CMD ["uwsgi", "--ini", "uwsgi.ini"]
