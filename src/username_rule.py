"""模拟一个产品的「用户名校验」规则。

真实项目里，这段规则来自：需求文档 / 原型图 / 数据库字段定义（比如 varchar(13)）。
这里我们假设：用户名 6-13 位，只能包含字母、数字、下划线。

注意：把 6 和 13 写成常量，而不是散落在代码里——
这就是「参数化思维」，规则一变只改一处。
"""

import re

MIN_LEN = 6
MAX_LEN = 13
PATTERN = re.compile(r"^[A-Za-z0-9_]+$")


def check_username(name: str) -> tuple[bool, str]:
    """校验用户名，返回 (是否通过, 提示信息)。"""
    if not name:
        return False, "用户名不能为空"
    if len(name) < MIN_LEN or len(name) > MAX_LEN:
        return False, f"用户名长度应为 {MIN_LEN}-{MAX_LEN} 位"
    if not PATTERN.match(name):
        return False, "用户名只能包含字母、数字、下划线"
    return True, "校验通过"
