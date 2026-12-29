FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1
WORKDIR /app

# Không có requirements.txt: web chỉ dùng thư viện chuẩn, nên không có bước pip

COPY index.html web.py ./

ENV DATA_DIR=/data \
    PORT=8080

EXPOSE 8080
CMD ["python", "web.py"]
