"""生成一个模拟的线上日志 app.log（约 300 行）。

运行：
    .venv\\Scripts\\python.exe make_log.py
"""

import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(42)

OUT = Path(__file__).parent / "app.log"

MSGS = [
    ("INFO",  "UserController", "查询用户成功 userId={uid}"),
    ("INFO",  "OrderController", "创建订单 orderId={oid} amount={amt}"),
    ("INFO",  "OrderService", "订单支付成功 orderId={oid}"),
    ("WARN",  "OrderService", "库存不足 orderId={oid} skuId={sku}"),
    ("WARN",  "UserService", "登录失败，密码错误 userId={uid}"),
    ("ERROR", "OrderService", "扣减库存失败 orderId={oid} 原因=DataAccessException"),
    ("ERROR", "PayService", "调用支付网关超时 orderId={oid} 耗时=30001ms"),
    ("ERROR", "UserService", "用户不存在 userId={uid}"),
    ("INFO",  "PayService", "支付回调成功 orderId={oid}"),
    ("ERROR", "OrderService", "订单状态异常 orderId={oid} 当前状态=已取消"),
]

start = datetime(2026, 12, 4, 8, 0, 0)
lines = []

for i in range(300):
    t = start + timedelta(seconds=i * 47 + random.randint(0, 20))
    level, cls, msg = random.choice(MSGS)
    text = msg.format(
        uid=random.choice([1001, 1002, 1003, 1004, 1005]),
        oid=random.choice([5001, 5002, 5003, 5004, 5005]),
        amt=random.choice([99, 199, 299, 880]),
        sku=random.choice([101, 102, 103]),
    )
    thread = f"http-nio-8080-exec-{random.randint(1, 8)}"
    lines.append(f"{t.strftime('%Y-%m-%d %H:%M:%S.%f')[:-3]} {level:<5} [{thread}] c.e.demo.{cls} - {text}")

OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"已生成 {OUT}，共 {len(lines)} 行")
