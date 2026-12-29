"""Service ghi dữ liệu.

Nghe mọi cảm biến trên topic tram/+/nhiet-do, kiểm tra từng message,
message hợp lệ thì ghi thêm một dòng JSON vào DATA_DIR/readings.jsonl.
Message rác thì bỏ qua và ghi log, không bao giờ để nó làm chết service.
"""

import json
import logging
import os
import signal
from pathlib import Path

import paho.mqtt.client as mqtt

MQTT_HOST = os.environ.get("MQTT_HOST", "localhost")
MQTT_PORT = int(os.environ.get("MQTT_PORT", "1883"))
DATA_DIR = Path(os.environ.get("DATA_DIR", "./data"))
LOG_LEVEL = os.environ.get("LOG_LEVEL", "INFO").upper()
TOPIC = "tram/+/nhiet-do"      # dấu + khớp đúng một tầng: tram/temp-01/nhiet-do, tram/temp-02/...

logging.basicConfig(
    level=LOG_LEVEL,
    format="%(asctime)s %(levelname)-7s %(name)s: %(message)s",
)
log = logging.getLogger("ghi-du-lieu")

stats = {"ok": 0, "rac": 0}
dang_dung = False   # True khi chính mình chủ động dừng: khi đó mất kết nối là chuyện bình thường


# --- Kiểm tra message: trả về bản ghi sạch, hoặc None nếu là rác -----------
def kiem_tra(payload: bytes):
    try:
        data = json.loads(payload)
    except (UnicodeDecodeError, json.JSONDecodeError):
        return None, "không phải JSON"
    if not isinstance(data, dict):
        return None, "JSON nhưng không phải object"
    for key in ("ts", "sensor", "temp_c"):
        if key not in data:
            return None, f"thiếu trường {key}"
    t = data["temp_c"]
    # bool là con của int trong Python: True sẽ lọt qua nếu không chặn riêng
    if isinstance(t, bool) or not isinstance(t, (int, float)):
        return None, "temp_c không phải số"
    if not -50 <= t <= 150:
        return None, f"temp_c ngoài khoảng hợp lý: {t}"
    return {"ts": str(data["ts"]), "sensor": str(data["sensor"]), "temp_c": float(t)}, None


# --- Mở file để ghi thêm, sửa dòng cuối nếu lần trước bị giết giữa chừng ----
def mo_file(path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.stat().st_size > 0:
        with path.open("rb") as f:
            f.seek(-1, os.SEEK_END)
            if f.read(1) != b"\n":
                # Dòng cuối bị cắt dở. Không thêm \n thì bản ghi kế tiếp
                # sẽ dính vào nó và hỏng luôn cả hai dòng.
                log.warning("dòng cuối của file bị cắt dở, xuống dòng trước khi ghi tiếp")
                with path.open("ab") as fa:
                    fa.write(b"\n")
    return path.open("a", encoding="utf-8")


def main():
    out_path = DATA_DIR / "readings.jsonl"
    out = mo_file(out_path)
    log.info("ghi vào %s", out_path)

    def on_connect(client, userdata, flags, reason_code, properties):
        if reason_code.is_failure:
            log.error("broker từ chối kết nối: %s", reason_code)
            return
        # Subscribe TRONG on_connect: mỗi lần nối lại đều subscribe lại.
        # Subscribe một lần ở ngoài thì sau khi broker khởi động lại sẽ không nhận gì nữa.
        client.subscribe(TOPIC, qos=0)
        log.info("đã nối broker, nghe %s", TOPIC)

    def on_disconnect(client, userdata, flags, reason_code, properties):
        if not dang_dung:
            log.warning("mất kết nối broker (%s), tự nối lại", reason_code)

    def on_message(client, userdata, msg):
        record, loi = kiem_tra(msg.payload)
        if record is None:
            stats["rac"] += 1
            log.warning("bỏ message rác trên %s: %s (%r)", msg.topic, loi, msg.payload[:80])
            return
        out.write(json.dumps(record, ensure_ascii=False) + "\n")
        out.flush()              # đẩy từ bộ đệm Python xuống hệ điều hành
        os.fsync(out.fileno())   # bắt hệ điều hành ghi xuống đĩa thật, mất điện cũng không mất
        stats["ok"] += 1
        if stats["ok"] % 60 == 0:
            log.info("đã ghi %d bản ghi, bỏ %d rác", stats["ok"], stats["rac"])

    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="ghi-du-lieu")
    client.on_connect = on_connect
    client.on_disconnect = on_disconnect
    client.on_message = on_message
    client.reconnect_delay_set(min_delay=1, max_delay=10)

    def handle_stop(signum, frame):
        global dang_dung
        dang_dung = True
        log.info("nhận %s, dừng", signal.Signals(signum).name)
        client.disconnect()      # loop_forever bên dưới sẽ thoát ra

    signal.signal(signal.SIGTERM, handle_stop)
    signal.signal(signal.SIGINT, handle_stop)

    client.connect_async(MQTT_HOST, MQTT_PORT, keepalive=30)
    # retry_first_connection: broker chưa sẵn sàng thì cứ thử lại, đừng chết
    client.loop_forever(retry_first_connection=True)

    out.close()
    log.info("đã dừng: ghi %d, bỏ %d rác", stats["ok"], stats["rac"])


if __name__ == "__main__":
    main()
