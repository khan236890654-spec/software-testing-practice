"""一个真的会校验 token 的迷你接口服务（练习用）。

启动：
    .venv\\Scripts\\python.exe src\\auth_server.py

接口：
    POST /login     body: {"username": "...", "password": "..."}
                    → 成功 200 {"code":200,"token":"..."}
                    → 失败 401 {"code":401,"msg":"用户名或密码错误"}

    GET  /profile   header: Authorization: Bearer <token>
                    → 有有效 token 200 {"username":"..."}
                    → 没有/无效 token 401 {"code":401,"msg":"未登录或 token 无效"}
"""

import json
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 8000

# 假装是数据库
USERS = {
    "testuser1": "123456",
    "testuser2": "abcdef",
}

# 已签发的 token → 用户名
TOKENS = {}


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, obj):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path == "/login":
            length = int(self.headers.get("Content-Length", 0))
            raw = self.rfile.read(length) if length else b"{}"
            try:
                data = json.loads(raw)
            except json.JSONDecodeError:
                return self._send(400, {"code": 400, "msg": "请求体不是合法 JSON"})

            username = data.get("username")
            password = data.get("password")

            if USERS.get(username) != password:
                # 统一提示，不透露是账号错还是密码错
                return self._send(401, {"code": 401, "msg": "用户名或密码错误"})

            token = f"token-{username}-{int(time.time() * 1000)}"
            TOKENS[token] = username
            return self._send(200, {"code": 200, "token": token})

        self._send(404, {"code": 404, "msg": "接口不存在"})

    def do_GET(self):
        if self.path == "/profile":
            auth = self.headers.get("Authorization", "")
            token = auth.replace("Bearer ", "").strip()

            if not token:
                return self._send(401, {"code": 401, "msg": "缺少 token"})
            if token not in TOKENS:
                return self._send(401, {"code": 401, "msg": "token 无效或已过期"})

            return self._send(200, {"username": TOKENS[token]})

        self._send(404, {"code": 404, "msg": "接口不存在"})

    def log_message(self, fmt, *args):
        # 把访问日志打到控制台，方便观察
        print(f"[{self.log_date_time_string()}] {args[0] if args else ''}")


if __name__ == "__main__":
    print(f"服务启动：http://127.0.0.1:{PORT}")
    print("接口：POST /login  |  GET /profile")
    print("按 Ctrl+C 停止")
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
