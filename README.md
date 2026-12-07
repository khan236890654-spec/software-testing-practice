# 软件测试练习项目

[![tests](https://github.com/khan236890654-spec/software-testing-practice/actions/workflows/tests.yml/badge.svg)](https://github.com/khan236890654-spec/software-testing-practice/actions)

基于 pytest 的测试练习项目，覆盖密码强度校验、用户名校验和 PetStore 宠物接口，使用 YAML 数据驱动和 Allure 生成可视化报告。

## 项目简介

这是一个个人学习项目，用于练习自动化测试的完整流程。项目包含三个模块：密码强度校验（11 条用例）、用户名校验（9 条用例）、PetStore 宠物接口（6 条用例）。特点是测试数据外置到 YAML 文件、接口请求封装成独立一层、使用 Allure 生成可视化报告。

## 技术栈

| 分类 | 使用 |
|---|---|
| 语言 | Python 3.11 |
| 测试框架 | pytest 9.2 |
| 接口请求 | requests 2.34 |
| 数据驱动 | PyYAML 6.0 |
| 测试报告 | Allure 2.46 |
| 版本管理 | Git / GitHub |

## 目录结构

```
测试学习/
├── api/                    # 接口封装层（一个接口一个函数）
│   └── pet_api.py
├── config/                 # 环境配置（dev / test）
│   ├── dev.yaml
│   ├── test.yaml
│   └── settings.py         # 配置加载器
├── data/                   # 测试数据（YAML，加用例不用改代码）
│   └── password_cases.yaml
├── src/                    # 被测代码
│   ├── username_rule.py
│   └── password_rule.py
├── tests/                  # 测试用例
│   └── ...
├── .github/workflows/      # CI：每次推送自动跑测试
│   └── tests.yml
├── conftest.py             # 共享 fixture
├── pytest.ini              # pytest 配置
└── requirements.txt
```

## 测试覆盖范围

### 密码强度校验（11 条）

- 规则：长度 8-20 位、必须含大小写字母和数字、不允许空格
- 覆盖：长度五点法 7/8/14/20/21、缺大小写/数字各 1 条、含空格、空值、组合违规
- 方式：YAML 数据驱动 + @pytest.mark.parametrize 参数化


### 用户名校验（9 条）

- 规则：长度 6-13 位，只允许字母、数字、下划线
- 覆盖：长度边界 5 条 + 等价类 4 条（合法混合/中文/特殊符号/空）
- 方式：@pytest.mark.parametrize 参数化，5 组边界值 + 4 组等价类

### 宠物接口（6 条）

- 规则：PetStore 接口文档规定 name、photoUrls 为必填字段；查询不存在的 id 应返回 404 和错误信息
- 覆盖：查询存在（状态码+id+name）、查询不存在（404+错误信息）、创建缺必填字段
- 方式：requests 封装到 api/ 层，测试只调用接口函数并断言


## 测试设计说明

1. 为什么断言要分协议层和业务层？有可能出现返回状态码200，但是返回的请求体与预期不一致。
2. 为什么一条用例只验证一个规则？只有一条用例对应一个错误，才能更快更好的找到问题所在。
3. 为什么用 YAML 放数据？yaml第一是方便，可以加用例不用改代码；第二是可以让不懂代码的人也能增加用例。


## 如何运行

```bash
# 1. 创建虚拟环境
python -m venv .venv

# 2. 安装依赖
.venv\Scripts\python.exe -m pip install -r requirements.txt

# 3. 运行全部测试
.venv\Scripts\python.exe -m pytest -q

# 4. 只跑某个文件
.venv\Scripts\python.exe -m pytest tests/test_password.py -q

# 5. 生成 Allure 报告（需要先安装 Allure 命令行工具）
.venv\Scripts\python.exe -m pytest --alluredir=allure-results --clean-alluredir
allure serve allure-results
```

当前结果：**33 passed, 2 xfailed**

### 切换测试环境

默认使用 `config/dev.yaml`。切换到 test 环境：

```powershell
$env:TEST_ENV="test"
pytest -q

```
## 已知问题

| 用例 | 缺陷 | 处理 |
|---|---|---|
| `test_username_spaces` | 纯空格用户名提示「长度错误」，应提示「不能为空」（校验前未做 trim） | `@pytest.mark.xfail` 标记，待开发修复 |
| `test_create_pet_without_name` | 创建宠物缺 name / photoUrls 仍返回 200（未校验必填字段） | `@pytest.mark.xfail` 标记，属接口方缺陷 |

## 后续计划

- 把接口基础地址抽到 `config/`，支持多环境（测试/预发/生产）切换
- 加统一日志和断言封装，失败时能直接定位
- 接入 GitHub Actions，每次提交自动跑测试
- 补 Allure 的 feature / story 标签，让报告按业务模块分组