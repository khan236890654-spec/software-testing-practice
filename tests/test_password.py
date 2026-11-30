from pathlib import Path

import pytest
import yaml

from src.password_rule import check_password

# __file__ = 当前这个 py 文件；parent = tests/；parent.parent = 项目根
DATA = Path(__file__).parent.parent / "data" / "password_cases.yaml"

with open(DATA, encoding="utf-8") as f:
    CASES = yaml.safe_load(f)          # 读出来就是一个列表，每项是字典


@pytest.mark.parametrize("case", CASES, ids=[c["id"] for c in CASES])
def test_password(case):
    ok, msg = check_password(case["pwd"])
    assert ok == case["ok"], f"输入 {case['pwd']!r}，期望 {case['ok']}，实际 {ok}"
    assert case["msg"] in msg, f"期望含「{case['msg']}」，实际「{msg}」"


