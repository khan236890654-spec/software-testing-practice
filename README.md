# 软件测试练习项目

## 这是什么

这是我学习软件测试期间做的练习项目，包含用户名校验的单元测试、PetStore 接口的自动化测试，以及对应的测试用例表。

## 技术栈

- Python 3.11
- pytest 9.2
- requests

## 怎么运行

在项目根目录执行：

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```
在PyCorm里直接运行测试用例
## 目录结构

<!-- TODO: 每个文件夹/文件是干什么的，一行一个。
     提示：.venv / src / tests / conftest.py / pytest.ini

```
测试学习/
├── .venv/            ← 装着这个项目要用的所有第三方包
├── src/              ← 就是“产品代码”，username_rule.py 在里面。真实项目里这里放开发写的功能
├── tests/            ← 所有 test_*.py，放测试用例，
├── conftest.py       ← 放共享的 fixture，pytest 自动读取
└── pytest.ini        ← 定义 testpaths、addopts 这些运行参数
```
-->

## 测试覆盖了什么

<!-- TODO: 按模块列，每个模块一句话。可以照抄下面的格式。 -->

### 用户名校验（单元测试）

- 边界值：5 / 6 / 10 / 13 / 14 位
- 等价类：数字/汉字/字母/空格/特殊字符
- 已知缺陷：空白字符未 trim

### 宠物接口（接口测试）

- 正常场景：id=888001
- 异常场景：id=9999999
- 已知缺陷：必填字段未校验（缺 name / photoUrls 仍返回 200）

## 已知问题

<!-- TODO: 列出所有 xfail 的用例，说明是什么缺陷、为什么暂时不修。 -->

| 用例 | 问题 | 处理方式 |
|---|---|---|
| `test_username_spaces` | 用户名输入 3 个空格，系统提示「长度应为 6-13 位」。用户实际是没填内容，应提示「不能为空」。原因是校验前未做 trim | 已用 `@pytest.mark.xfail` 标记；需开发在 `check_username` 开头加 `name.strip()`，再做空值判断 |
| `test_create_pet_without_name` | 创建宠物接口只传 `id`（缺必填字段 `name`、`photoUrls`），服务端仍返回 200 并创建成功，未做必填校验 | 已用 `@pytest.mark.xfail` 标记；属接口方缺陷，本地无法修复，需反馈给接口提供方 |

## 我学到了什么

<!-- TODO: 3-5 条，用你自己的话写，别抄。写不出来的说明还没掌握。 -->

1. assert 预期和实际对比
2. r.json()["""] == "" 用这个来查看业务层返回的数据是否正确
3. 写测试的格式def test_**():r = requests.get/post(url**/** timeout=10) assert r.status_code == 200
