"""创建一个练习数据库：test.db

运行一次即可（重复运行会覆盖）：
    .venv\\Scripts\\python.exe make_db.py
"""

import sqlite3
from pathlib import Path

DB = Path(__file__).parent / "test.db"

if DB.exists():
    DB.unlink()

conn = sqlite3.connect(DB)
cur = conn.cursor()

cur.executescript("""
CREATE TABLE users (
    id      INTEGER PRIMARY KEY,
    name    TEXT NOT NULL,
    city    TEXT,
    level   TEXT,          -- 普通 / VIP
    status  TEXT           -- 正常 / 禁用
);

CREATE TABLE orders (
    id          INTEGER PRIMARY KEY,
    user_id     INTEGER,
    amount      REAL,
    status      TEXT,      -- 待付款 / 已支付 / 已取消
    created_at  TEXT
);

INSERT INTO users VALUES
 (1, '张三', '北京', 'VIP',  '正常'),
 (2, '李四', '北京', '普通', '正常'),
 (3, '王五', '上海', 'VIP',  '正常'),
 (4, '赵六', '广州', '普通', '禁用'),
 (5, '孙七', '深圳', '普通', '正常'),
 (6, '周八', '北京', '普通', '正常');

INSERT INTO orders VALUES
 (1, 1, 299.0, '已支付', '2026-11-01'),
 (2, 1,  99.0, '已支付', '2026-11-05'),
 (3, 2, 150.0, '已付款', '2026-11-08'),
 (4, 2, 199.0, '已取消', '2026-11-10'),
 (5, 3, 880.0, '已支付', '2026-11-12'),
 (6, 3,  50.0, '待付款', '2026-12-01'),
 (7, 5, 120.0, '已支付', '2026-12-02');
""")

conn.commit()
conn.close()
print(f"已创建 {DB}")
print("表：users（6 行）、orders（7 行）")
