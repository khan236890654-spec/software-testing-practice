"""第一个接口探索脚本：看看一个真实接口返回了什么。

运行：
    .venv\\Scripts\\python.exe explore_api.py
"""

import requests


def show(pid):
    url = f"https://petstore.swagger.io/v2/pet/{pid}"
    r = requests.get(url, timeout=10)

    print("=" * 60)
    print(f"请求 /pet/{pid}   →   状态码 {r.status_code}")
    print("Content-Type:", r.headers.get("Content-Type"))
    print("原始文本（前 200 字）:", r.text[:200])

    data = r.json()          # 把 JSON 文本变成 Python 字典
    print("转成 dict 后:", type(data).__name__)

    if r.status_code == 200:
        print("这是【正常】响应，字段有:", list(data.keys()))
        print("  data['id']   =", data["id"])
        print("  data['name'] =", data["name"])
    else:
        print("这是【异常】响应，字段有:", list(data.keys()))
        print("  没有 id 这个字段，所以 data['id'] 会报 KeyError")
    print()


show(10)   # 一个存在的 id
show(1)    # 一个不存在的 id
