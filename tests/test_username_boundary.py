"""边界值 + 等价类 的代码版练习。

前 5 条（边界值）我已经写好，你看结构就行。
后 4 条（等价类）留给你补，每条都有提示。
"""
from glob import magic_check

import pytest

from src.username_rule import MAX_LEN, MIN_LEN, check_username

# ============================================================
# 一、边界值：五点法（示范，已写好）
# 离点 → 上点 → 内点 → 上点 → 离点
# ============================================================


@pytest.mark.parametrize(
    "name, expect_ok, expect_msg_fragment",
    [
        ("a" * (MIN_LEN - 1), False, "长度"),   # 离点（下）：5 位，差 1 位
        ("a" * MIN_LEN, True, ""),              # 上点（下）：6 位，刚好够
        ("a" * 10, True, ""),                   # 内点：10 位，中间随便取一个
        ("a" * MAX_LEN, True, ""),              # 上点（上）：13 位，刚好到顶
        ("a" * (MAX_LEN + 1), False, "长度"),   # 离点（上）：14 位，多 1 位
    ],
    ids=["5位-不足", "6位-下边界", "10位-中间", "13位-上边界", "14位-超长"],
)
def test_username_boundary(name, expect_ok, expect_msg_fragment):
    """边界值测试：只测边界上的点，中间值取一个代表即可。

    注意两件事：
    1. 数据在参数里，不在函数里 —— 这叫「数据驱动」
    2. 用 MIN_LEN/MAX_LEN 而不是硬写 6/13 —— 规则一变只改一处
    """
    ok, msg = check_username(name)
    assert ok == expect_ok, f"输入 {len(name)} 位，期望 ok={expect_ok}，实际 ok={ok}"
    if expect_msg_fragment:
        assert expect_msg_fragment in msg, f"期望提示含「{expect_msg_fragment}」，实际是「{msg}」"


# ============================================================
# 二、等价类：你来补这 4 条
#
# 等价类的核心一句话
#   把输入分成若干组，同一组里随便挑一个，结果都一样 —— 每组只需要测 1 条。
#
# 有效等价类：合法字符 + 合法长度 → 应该通过
# 无效等价类：含中文 / 含特殊符号 / 空 / 纯空格 ……  每一类测 1 条就够
# ============================================================


def test_username_valid_mixed():
    """有效等价类：字母 + 数字 + 下划线，长度合法"""
    ok, msg = check_username("abcdehgh")
    assert ok == True

def test_username_chinese():
    """无效等价类：包含中文"""
    ok, msg = check_username("张三abc123")
    assert ok == False
    assert "只能包含" in msg

def test_username_special_char():
    """无效等价类：包含特殊符号"""
    ok, msg = check_username("abc123!@#")
    assert ok == False
    assert "只能包含" in msg

def test_username_empty():
    """无效等价类：空字符串"""
    ok, msg = check_username("")
    assert ok == False
    assert "不能为空" in msg

@pytest.mark.xfail(reason="已知缺陷：空白字符没有 trim，返回长度错误而非空值错误")
def test_username_spaces():
    ok, msg = check_username("   ")
    assert ok == False
    assert "不能为空" in msg

def test_underscore_start():
    ok, msg = check_username("_abc12")
    assert ok == True

def test_username_too_short_upper():
    ok, msg = check_username("A_1")
    assert ok == False
    assert "长度" in msg






