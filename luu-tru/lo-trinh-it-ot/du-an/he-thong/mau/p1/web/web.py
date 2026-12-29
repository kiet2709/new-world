"""Trang web xem số liệu.

Chỉ dùng thư viện chuẩn của Python, không cần cài gì thêm.
  /              trang HTML (index.html), tự hỏi API mỗi 2 giây
  /api/moi-nhat  JSON: N bản ghi mới nhất của từng cảm biến
  /healthz       trả "ok", để kiểm tra service còn sống
"""

import json
import logging
import os
import signal
from collections import deque
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

DATA_FILE = Path(os.environ.get("DATA_DIR", "./data")) / "readings.jsonl"
PORT = int(os.environ.get("PORT", "8080"))
INDEX = (Path(__file__).parent / "index.html").read_bytes()

logging.basicConfig(level="INFO", format="%(asctime)s %(levelname)-7s web: %(message)s")
log = logging.getLogger()


# --- Generator: đọc từng dòng, trả từng bản ghi, không nạp cả file vào RAM ----
def doc_ban_ghi(path: Path):
    """Trả lần lượt từng bản ghi hợp lệ. Dòng hỏng (ví dụ bị cắt dở) thì bỏ qua."""
    try:
        f = path.open(encoding="utf-8")
    except FileNotFoundError:
        return                      # chưa có dữ liệu: generator rỗng
    with f:
        for line in f:              # file object tự là một iterator: mỗi lần một dòng
            try:
                yield json.loads(line)
            except json.JSONDecodeError:
                continue


def moi_nhat(n: int):
    # deque(maxlen=n) chỉ giữ n phần tử cuối: file 1 GB thì RAM vẫn chỉ cỡ n bản ghi.
    # Nếu viết list(doc_ban_ghi(...))[-n:] thì cả file nằm trong RAM trước rồi mới cắt.
    theo_cam_bien = {}
    tong = 0
    for r in doc_ban_ghi(DATA_FILE):
        tong += 1
        theo_cam_bien.setdefault(r["sensor"], deque(maxlen=n)).append(r)
    return {"tong_ban_ghi": tong, "cam_bien": {k: list(v) for k, v in sorted(theo_cam_bien.items())}}


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body: bytes, ctype: str):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/":
            self._send(200, INDEX, "text/html; charset=utf-8")
        elif url.path == "/api/moi-nhat":
            try:
                n = max(1, min(500, int(parse_qs(url.query).get("n", ["60"])[0])))
            except ValueError:
                n = 60
            body = json.dumps(moi_nhat(n), ensure_ascii=False).encode()
            self._send(200, body, "application/json; charset=utf-8")
        elif url.path == "/healthz":
            self._send(200, b"ok", "text/plain")
        else:
            self._send(404, b"khong co trang nay", "text/plain")

    def log_message(self, fmt, *args):
        pass                        # tắt log mỗi request, trang tự hỏi 2 giây một lần sẽ rất ồn


if __name__ == "__main__":
    log.info("đọc %s, mở http://localhost:%d", DATA_FILE, PORT)
    server = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)

    def handle_stop(signum, frame):
        raise KeyboardInterrupt     # SIGTERM xử lý y như Ctrl+C: thoát khỏi serve_forever

    signal.signal(signal.SIGTERM, handle_stop)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        log.info("dừng")
    finally:
        server.server_close()
