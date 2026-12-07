"""鉴权接口测试：5 条用例。

运行：
    .venv\\Scripts\\python.exe -m pytest tests\\test_auth.py -q

前提：先启动服务
    .venv\\Scripts\\python.exe src\\auth_server.py
"""

import pytest
import requests

BASE = "http://127.0.0.1:8000"


# ============================================================
# 用例 1：登录成功（已写好，看结构）
# ============================================================
def test_login_success():
    r = requests.post(
        f"{BASE}/login",
        json={"username": "testuser1", "password": "123456"},
        timeout=5,
    )
    assert r.status_code == 200
    assert "token" in r.json()


# ============================================================
# 用例 2：密码错误（你来写）
# 接口：POST /login，body 里 password 传错的
# 期望：状态码 401，响应里含「用户名或密码错误」
# ============================================================
def test_login_wrong_password():
    r = requests.post(
        f"{BASE}/login",
        json={"username": "testuser1", "password": "错误的密码"},
        timeout=5,
    )
    assert r.status_code == 401  # 状态码是？
    assert "用户名或密码错误" in r.text  # 响应里应该有哪句话？


# ============================================================
# 用例 3：不带 token 访问 /profile（你来写）
# 接口：GET /profile，不带任何请求头
# 期望：状态码 401，响应里含「缺少 token」
# ============================================================
def test_profile_without_token():
    r = requests.get(f"{BASE}/profile", timeout=5)
    assert r.status_code == 401
    assert "缺少 token" in r.text

# ============================================================
# 用例 4：带无效 token（你来写）
# 接口：GET /profile，请求头 Authorization: Bearer fake-token
# 期望：状态码 401
#
# 提示：请求头是这样传的
#   headers={"Authorization": "Bearer 你的token"}
# ============================================================
def test_profile_with_invalid_token():
    r = requests.get(
        f"{BASE}/profile",
        headers={"Authorization": "Bearer fake-token-123"},
        timeout=5,
    )
    assert r.status_code == 401


# ============================================================
# 用例 5 的前置：登录拿 token（已写好）
# 这是「接口关联」的标准解法：上一步的结果，通过 fixture 传给下一步
# ============================================================
@pytest.fixture(scope="module")
def token():
    r = requests.post(
        f"{BASE}/login",
        json={"username": "testuser1", "password": "123456"},
        timeout=5,
    )
    assert r.status_code == 200
    return r.json()["token"]


# ============================================================
# 用例 5：带有效 token 访问 /profile（已写好）
# ============================================================
def test_profile_with_valid_token(token):
    r = requests.get(
        f"{BASE}/profile",
        headers={"Authorization": f"Bearer {token}"},
        timeout=5,
    )
    assert r.status_code == 200
    assert r.json()["username"] == "testuser1"


# ============================================================
# 写完之后
# ============================================================
# 1. 跑： pytest tests\test_auth.py -q
# 2. 期望：5 passed
# 3. 看失败信息怎么提示的
