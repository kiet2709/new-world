# Ảnh nền: Python 3.12 bản slim (Debian rút gọn)
FROM python:3.12-slim

# In log ra ngay, không giữ trong bộ đệm của Python
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# 1) Thứ ÍT thay đổi đi trước: danh sách thư viện + cài thư viện
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 2) Thứ HAY thay đổi đi sau: code
COPY cam_bien.py .

# Cấu hình mặc định — compose ghi đè bằng `environment:`
ENV SENSOR_ID=temp-01 \
    INTERVAL=1.0 \
    MQTT_HOST=mosquitto \
    LOG_LEVEL=INFO

# Dạng mảng (exec form): python là tiến trình số 1, nhận thẳng SIGTERM
CMD ["python", "cam_bien.py"]
