"""跑一条 SQL 并打印结果。

用法：
    .venv\\Scripts\\python.exe q.py "SELECT * FROM users"
    .venv\\Scripts\\python.exe q.py "SELECT * FROM users WHERE city='北京'"
"""

import sqlite3
import sys

if len(sys.argv) < 2:
    print('用法: python q.py "你的 SQL"')
    sys.exit(1)

sql = sys.argv[1]

conn = sqlite3.connect("test.db")
cur = conn.execute(sql)

cols = [d[0] for d in cur.description] if cur.description else []
rows = cur.fetchall()

if not cols:
    print("执行成功（没有返回数据）")
else:
    print(" | ".join(cols))
    print("-" * 40)
    for r in rows:
        print(" | ".join("NULL" if v is None else str(v) for v in r))
    print(f"\n共 {len(rows)} 行")

conn.close()
