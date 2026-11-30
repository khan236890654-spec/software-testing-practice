import requests
import pytest


def test_demo_add():
    """最简单的断言：跑通就说明环境没问题"""
    assert 1 + 1 == 2


@pytest.mark.parametrize(
    "a, b, expect",
    [(1, 2, 3), (0, 0, 0), (-1, 1, 0)],
    ids=["正数相加", "零加零", "正负相消"],
)
def test_param(a, b, expect):
    """参数化：一份代码跑多组数据，这就是数据驱动的最小形态"""
    assert a + b == expect


def test_public_api():
    """第一个接口测试：发请求 → 断言状态码 """
    r = requests.get("https://www.baidu.com", timeout=10)
    assert r.status_code == 200
    assert len(r.text) > 0
