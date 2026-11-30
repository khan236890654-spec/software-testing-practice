"""密码强度校验（被测代码）。

规则来自需求：
  1. 长度 8-20 位
  2. 必须同时包含：大写字母、小写字母、数字
  3. 不允许包含空格
"""

import re

MIN_LEN = 8
MAX_LEN = 20


def check_password(pwd: str) -> tuple[bool, str]:
    """校验密码强度，返回 (是否通过, 提示信息)。"""
    if not pwd:
        return False, "密码不能为空"
    if len(pwd) < MIN_LEN or len(pwd) > MAX_LEN:
        return False, f"密码长度应为 {MIN_LEN}-{MAX_LEN} 位"
    if " " in pwd:
        return False, "密码不能包含空格"
    if not re.search(r"[A-Z]", pwd):
        return False, "密码必须包含大写字母"
    if not re.search(r"[a-z]", pwd):
        return False, "密码必须包含小写字母"
    if not re.search(r"[0-9]", pwd):
        return False, "密码必须包含数字"
    return True, "校验通过"
