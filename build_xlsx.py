# -*- coding: utf-8 -*-
"""把《测试命名速查表.md》排成适合手机竖屏复习的 xlsx。"""
import math
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

OUT = "测试命名速查表.xlsx"

INK = "1F2937"
NAVY = "1F3864"
BLUE = "2F5597"
BLUE_LT = "DCE6F5"
GRAY_HDR = "F2F2F2"
BAND = "F7F9FC"
WARN = "FFF2CC"
OK = "E2EFDA"
BAD = "FCE4E4"
WHITE = "FFFFFF"
RED = "C00000"
GREEN = "1E6B33"

FONT_CN = "Microsoft YaHei"
FONT_CODE = "Consolas"

W_A, W_B = 18.0, 40.0

thin = Side(style="thin", color="D9D9D9")
box = Border(left=thin, right=thin, top=thin, bottom=thin)

wb = Workbook()
ws = wb.active
ws.title = "速查表"
ws.sheet_view.showGridLines = False
ws.column_dimensions["A"].width = W_A
ws.column_dimensions["B"].width = W_B

# 记录每行用到的字体/字号/是否等宽，供最后估算行高
meta = {}
r = 1


def reg(row, width, size, code_a=False, code_b=False, merged=False):
    meta[row] = dict(width=width, size=size, code_a=code_a, code_b=code_b, merged=merged)


def chars_units(text, code, size):
    """把一段文本换算成「列宽单位」的横向占用。"""
    unit = size / 11.0
    total = 0.0
    for ch in text:
        if ch == "\n":
            total += 999
            continue
        wide = ord(ch) > 127
        if code:
            u = 1.10
        elif wide:
            u = 2.05
        else:
            u = 0.85
        total += u * unit
    return total


def lines_needed(text, width, code, size):
    if text is None:
        return 1
    text = str(text)
    usable = max(width - 1.6, 4.0)
    lines = 0
    for seg in text.split("\n"):
        if seg == "":
            lines += 1
            continue
        lines += max(1, math.ceil(chars_units(seg, code, size) / usable))
    return max(1, lines)


def apply_heights():
    for row, info in meta.items():
        size = info["size"]
        if info["merged"]:
            lines = lines_needed(ws.cell(row=row, column=1).value,
                                 info["width"], info["code_a"], size)
        else:
            lines = max(
                lines_needed(ws.cell(row=row, column=1).value, W_A, False, size),
                lines_needed(ws.cell(row=row, column=2).value, W_B, info["code_b"], size),
            )
        ws.row_dimensions[row].height = max(24.0, lines * (size * 1.55) + 8.0)


def title(text, sub):
    global r
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
    c = ws.cell(row=r, column=1, value=text)
    c.font = Font(name=FONT_CN, size=18, bold=True, color=WHITE)
    c.fill = PatternFill("solid", fgColor=NAVY)
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    reg(r, W_A + W_B, 18, merged=True)
    r += 1

    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
    c = ws.cell(row=r, column=1, value=sub)
    c.font = Font(name=FONT_CN, size=10.5, color="404040")
    c.fill = PatternFill("solid", fgColor=BLUE_LT)
    c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True, indent=1)
    reg(r, W_A + W_B, 10.5, merged=True)
    r += 2


def section(num, text):
    global r
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
    c = ws.cell(row=r, column=1, value=f"{num}  {text}")
    c.font = Font(name=FONT_CN, size=13, bold=True, color=WHITE)
    c.fill = PatternFill("solid", fgColor=BLUE)
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    reg(r, W_A + W_B, 13, merged=True)
    r += 1


def subhead(text):
    global r
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
    c = ws.cell(row=r, column=1, value=text)
    c.font = Font(name=FONT_CN, size=11.5, bold=True, color=BLUE)
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    reg(r, W_A + W_B, 11.5, merged=True)
    r += 1


def table_header(left, right):
    global r
    for col, text in ((1, left), (2, right)):
        c = ws.cell(row=r, column=col, value=text)
        c.font = Font(name=FONT_CN, size=10.5, bold=True, color=INK)
        c.fill = PatternFill("solid", fgColor=GRAY_HDR)
        c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        c.border = box
    reg(r, W_A, 10.5)
    r += 1


def rows(pairs, code=True, band=True):
    global r
    for i, (left, right) in enumerate(pairs):
        fill = BAND if (band and i % 2 == 1) else WHITE
        a = ws.cell(row=r, column=1, value=left)
        a.font = Font(name=FONT_CN, size=11, color=INK)
        a.fill = PatternFill("solid", fgColor=fill)
        a.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True, indent=1)
        a.border = box

        b = ws.cell(row=r, column=2, value=right)
        if code:
            b.font = Font(name=FONT_CODE, size=10.5, bold=True, color=RED)
        else:
            b.font = Font(name=FONT_CN, size=11, color=INK)
        b.fill = PatternFill("solid", fgColor=fill)
        b.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True, indent=1)
        b.border = box
        reg(r, W_A, 11, code_b=code)
        r += 1
    r += 1


def banner(text, fill, size=11.5, bold=False, color=INK, code=False):
    global r
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
    c = ws.cell(row=r, column=1, value=text)
    c.font = Font(name=FONT_CODE if code else FONT_CN, size=size, bold=bold, color=color)
    c.fill = PatternFill("solid", fgColor=fill)
    c.alignment = Alignment(horizontal="center" if code else "left",
                            vertical="center", wrap_text=True,
                            indent=0 if code else 1)
    c.border = box
    reg(r, W_A + W_B, size, code_a=code, merged=True)
    r += 1


# ── 封面 ───────────────────────────────────────────────────
title("测试命名速查表",
      "用法：先想中文叫什么，再照表拼。不用背，查就行。拼几次自然就记住，因为这些词会反复出现。")

# ── 一、公式 ───────────────────────────────────────────────
section("一、", "公式")
banner("test_<对象>_<结果或状态>", OK, size=12.5, bold=True, color=NAVY, code=True)
r += 1
table_header("中文", "英文")
rows([
    ("密码太短", "test_password_too_short"),
    ("用户名已存在", "test_username_already_exists"),
    ("订单找不到", "test_order_not_found"),
])

# ── 二、词表 ───────────────────────────────────────────────
section("二、", "词表（够用 90% 的场景）")
subhead("对象（名词）")
rows([
    ("密码", "password"),
    ("用户名", "username"),
    ("邮箱", "email"),
    ("手机号", "phone"),
    ("验证码", "code / captcha"),
    ("登录", "login"),
    ("注册", "register"),
    ("订单", "order"),
    ("购物车", "cart"),
    ("商品", "product"),
    ("用户", "user"),
    ("账号", "account"),
    ("接口", "api"),
    ("宠物（你的练习）", "pet"),
])

subhead("结果 / 状态（形容词）")
rows([
    ("有效、通过", "valid"),
    ("无效", "invalid"),
    ("成功", "success"),
    ("失败", "fail"),
    ("正确", "correct"),
    ("错误", "wrong"),
    ("为空", "empty"),
    ("太短", "too_short"),
    ("太长", "too_long"),
    ("缺少 X", "missing_X"),
    ("包含 X", "contains_X"),
    ("找不到", "not_found"),
    ("已存在", "already_exists"),
    ("重复", "duplicate"),
    ("过期", "expired"),
    ("锁定", "locked"),
    ("无权限", "forbidden"),
    ("未登录", "unauthorized"),
])

subhead("动作（动词）")
rows([
    ("查询", "get"),
    ("创建", "create"),
    ("更新", "update"),
    ("删除", "delete"),
    ("校验", "check"),
    ("提交", "submit"),
])

# ── 三、现成组合 ───────────────────────────────────────────
section("三、", "十个现成组合（直接抄）")
table_header("中文场景", "函数名")
rows([
    ("密码正确，校验通过", "test_password_valid"),
    ("密码太短", "test_password_too_short"),
    ("密码太长", "test_password_too_long"),
    ("密码缺小写字母", "test_password_missing_lowercase"),
    ("密码缺大写字母", "test_password_missing_uppercase"),
    ("密码缺数字", "test_password_missing_digit"),
    ("密码含空格", "test_password_contains_space"),
    ("密码为空", "test_password_empty"),
    ("用户名重复注册", "test_register_duplicate_username"),
    ("查询不存在的订单", "test_get_order_not_found"),
])

# ── 四、硬规则 ─────────────────────────────────────────────
section("四、", "三条硬规则")
table_header("规则", "说明")
rows([
    ("全小写 + 下划线", "不用驼峰 → testGetUser 错"),
    ("不用拼音", "test_mima_taiduan 错"),
    ("必须 test_ 开头", "否则 pytest 不收集"),
], code=False)

# ── 五、拼不出来 ───────────────────────────────────────────
section("五、", "拼不出来的时候（按顺序）")
table_header("步骤", "做法")
rows([
    ("1", "先查上面的词表"),
    ("2", "用最简单的词凑：test_password_case1 → 至少改成 test_password_case_short"),
    ("3", "实在想不出，拼音缩写也比 abc、not 好 —— 但优先查表"),
], code=False)

# ── 六、自检 ───────────────────────────────────────────────
section("六、", "自检")
banner("写完名字，问自己一句：", BLUE_LT, bold=True)
banner("三个月后，我在测试报告里看到 FAILED test_xxx，\n能不能立刻知道是哪一条？", WARN, size=11.5)
banner("能 → 合格          不能 → 重命名", OK)
r += 1

# ── 附：改名前对照（卡片式，手机好读） ────────────────────
section("附：", "你目前的命名对照")
for old, why, new in [
    ("test_password_min", "min 是「最小」，但没说是什么不行", "test_password_too_short"),
    ("test_password_abc", "abc 无意义", "test_password_missing_lowercase"),
    ("test_password_not", "not 无意义", "test_password_contains_space"),
    ("test_password_null", "null 一般指 None，空字符串用 empty", "test_password_empty"),
    ("test_yongli1", "拼音", "见「十个现成组合」"),
]:
    banner(f"你写的：{old}", BAD, size=11, color="8B1A1A", code=True)
    banner(f"问题：{why}", WHITE, size=11)
    is_code = new.startswith("test_")
    banner(f"改成：{new}", OK, size=11, bold=True, color=GREEN, code=is_code)
    r += 1

apply_heights()

ws.print_area = f"A1:B{r}"
ws.page_setup.orientation = "portrait"
ws.page_setup.fitToWidth = 1
ws.sheet_properties.pageSetUpPr.fitToPage = True

# ── 第二页：自测卡 ─────────────────────────────────────────
ws2 = wb.create_sheet("自测卡")
ws2.sheet_view.showGridLines = False
W2_A, W2_B = 20.0, 38.0
ws2.column_dimensions["A"].width = W2_A
ws2.column_dimensions["B"].width = W2_B

quiz = [
    ("密码正确，校验通过", "test_password_valid"),
    ("密码太短", "test_password_too_short"),
    ("密码太长", "test_password_too_long"),
    ("密码缺小写字母", "test_password_missing_lowercase"),
    ("密码缺大写字母", "test_password_missing_uppercase"),
    ("密码缺数字", "test_password_missing_digit"),
    ("密码含空格", "test_password_contains_space"),
    ("密码为空", "test_password_empty"),
    ("用户名重复注册", "test_register_duplicate_username"),
    ("查询不存在的订单", "test_get_order_not_found"),
    ("密码无效", "test_password_invalid"),
    ("验证码过期", "test_code_expired"),
    ("账号被锁定", "test_account_locked"),
    ("未登录访问", "test_unauthorized"),
    ("无权限删除订单", "test_delete_order_forbidden"),
    ("邮箱格式错误", "test_email_wrong_format"),
    ("手机号为空", "test_phone_empty"),
    ("购物车已有该商品", "test_cart_already_exists"),
    ("商品找不到", "test_product_not_found"),
    ("宠物名重复", "test_pet_duplicate"),
]

ws2.merge_cells(start_row=1, start_column=1, end_row=1, end_column=2)
c = ws2.cell(row=1, column=1, value="自测卡：先只看左列，在脑子里把名字拼出来，再瞄右列对答案")
c.font = Font(name=FONT_CN, size=11, bold=True, color=WHITE)
c.fill = PatternFill("solid", fgColor=NAVY)
c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True, indent=1)
ws2.row_dimensions[1].height = 40

for col, text in ((1, "中文场景"), (2, "答案")):
    c = ws2.cell(row=2, column=col, value=text)
    c.font = Font(name=FONT_CN, size=10.5, bold=True, color=INK)
    c.fill = PatternFill("solid", fgColor=GRAY_HDR)
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    c.border = box
ws2.row_dimensions[2].height = 22

for i, (cn, ans) in enumerate(quiz):
    rr = 3 + i
    fill = BAND if i % 2 == 1 else WHITE
    a = ws2.cell(row=rr, column=1, value=cn)
    a.font = Font(name=FONT_CN, size=11, color=INK)
    a.fill = PatternFill("solid", fgColor=fill)
    a.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True, indent=1)
    a.border = box
    b = ws2.cell(row=rr, column=2, value=ans)
    b.font = Font(name=FONT_CODE, size=10.5, color=RED)
    b.fill = PatternFill("solid", fgColor=fill)
    b.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True, indent=1)
    b.border = box
    lines = max(lines_needed(cn, W2_A, False, 11), lines_needed(ans, W2_B, True, 10.5))
    ws2.row_dimensions[rr].height = max(24.0, lines * 16.5 + 8)

wb.save(OUT)
print("saved", OUT, "last row:", r)
