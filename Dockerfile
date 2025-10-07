FROM python:3.11
WORKDIR /usr/cb_exchange_rates_mock

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

COPY requirements.txt requirements.txt

# hadolint ignore=DL3013,DL3042
RUN pip install --upgrade pip && pip install --no-cache-dir -r requirements.txt

COPY . .