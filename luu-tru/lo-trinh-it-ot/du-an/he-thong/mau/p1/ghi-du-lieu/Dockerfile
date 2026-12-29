FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY ghi_du_lieu.py .

ENV MQTT_HOST=mosquitto \
    DATA_DIR=/data \
    LOG_LEVEL=INFO

CMD ["python", "ghi_du_lieu.py"]
