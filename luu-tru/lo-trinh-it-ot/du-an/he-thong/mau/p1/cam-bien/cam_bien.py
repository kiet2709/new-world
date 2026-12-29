"""Cảm biến nhiệt độ giả.

Cứ INTERVAL giây sinh một số đo và gửi lên MQTT broker, topic tram/<SENSOR_ID>/nhiet-do.
Cấu hình hoàn toàn bằng biến môi trường, để cùng một image chạy được nhiều cảm biến.
"""

import json
import logging
import os
import random
import signal
import time
from datetime import datetime, timezone

import paho.mqtt.client as mqtt

# --- Cấu hình: đọc từ biến môi trường, có giá trị mặc định -----------------
SENSOR_ID = os.environ.get("SENSOR_ID", "temp-01")
INTERVAL = float(os.environ.get("INTERVAL", "1.0"))
MQTT_HOST = os.environ.get("MQTT_HOST", "localhost")
MQTT_PORT = int(os.environ.get("MQTT_PORT", "1883"))
LOG_LEVEL = os.environ.get("LOG_LEVEL", "INFO").upper()
TOPIC = f"tram/{SENSOR_ID}/nhiet-do"

# --- Logging: thay cho print ------------------------------------------------
logging.basicConfig(
    level=LOG_LEVEL,
    format="%(asctime)s %(levelname)-7s %(name)s: %(message)s",
)
log = logging.getLogger(SENSOR_ID)

# --- Dừng êm khi nhận SIGTERM (docker stop gửi tín hiệu này) ---------------
running = True


def handle_stop(signum, frame):
    global running
    log.info("nhận tín hiệu %s, dừng sau lần đo này", signal.Signals(signum).name)
    running = False


signal.signal(signal.SIGTERM, handle_stop)
signal.signal(signal.SIGINT, handle_stop)  # Ctrl+C khi chạy tay


# --- Mô phỏng: đi ngẫu nhiên quanh 25°C, thỉnh thoảng có gai nhiễu -----------
def simulate(start=25.0):
    value = start
    while True:
        value += random.gauss(0, 0.1)          # trôi chậm
        value += (25.0 - value) * 0.05         # bị kéo dần về 25
        reading = value
        if random.random() < 0.02:             # 2% số lần: gai nhiễu
            reading += random.choice([-1, 1]) * random.uniform(5, 10)
        yield round(reading, 2)


# --- MQTT: các hàm này do thư viện gọi, chạy trên luồng mạng riêng ----------
def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code.is_failure:
        log.error("broker từ chối kết nối: %s", reason_code)
    else:
        log.info("đã nối tới broker %s:%s", MQTT_HOST, MQTT_PORT)


def on_disconnect(client, userdata, flags, reason_code, properties):
    if running:
        log.warning("mất kết nối broker (%s), thư viện sẽ tự nối lại", reason_code)


def main():
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=SENSOR_ID)
    client.on_connect = on_connect
    client.on_disconnect = on_disconnect
    client.reconnect_delay_set(min_delay=1, max_delay=10)   # chờ 1s, 2s, 4s… tối đa 10s

    # connect_async + loop_start: nối ở luồng nền, broker chưa lên thì cứ thử lại,
    # chương trình không chết vì broker khởi động chậm hơn mình.
    client.connect_async(MQTT_HOST, MQTT_PORT, keepalive=30)
    client.loop_start()
    log.info("bắt đầu: interval=%ss, topic=%s", INTERVAL, TOPIC)

    sent = dropped = 0
    for value in simulate():
        if not running:
            break
        record = {
            "ts": datetime.now(timezone.utc).isoformat(timespec="milliseconds"),
            "sensor": SENSOR_ID,
            "temp_c": value,
        }
        if client.is_connected():
            client.publish(TOPIC, json.dumps(record), qos=0)
            sent += 1
        else:
            # QoS 0 và không có bộ đệm: mất kết nối thì số đo này mất luôn.
            # Giữ lại để gửi sau (QoS 1, bộ đệm) là chuyện của P3.
            dropped += 1
            log.debug("chưa có kết nối, bỏ số đo %.2f", value)

        if abs(value - 25.0) > 4:
            log.warning("giá trị bất thường: %.2f°C", value)
        if (sent + dropped) % 30 == 0:
            log.info("đã gửi %d, bỏ %d", sent, dropped)

        time.sleep(INTERVAL)

    client.disconnect()
    client.loop_stop()
    log.info("đã dừng: gửi %d, bỏ %d", sent, dropped)


if __name__ == "__main__":
    main()
