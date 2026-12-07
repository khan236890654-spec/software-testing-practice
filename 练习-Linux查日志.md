# 练习：Linux 查日志

> 环境：Git Bash（Git 自带的，不用装 Linux）
> 日志：`app.log`（300 行，模拟 Spring 应用输出）

---

## 一、打开 Git Bash

**方法 1**：在 `测试学习` 文件夹空白处**右键** → `Git Bash Here`

**方法 2**：开始菜单搜 `Git Bash` → 打开后输入：

```bash
cd /c/Users/sxzxo/Desktop/测试学习
```

> 注意路径写法：Windows 的 `C:\` 在 Git Bash 里写成 `/c/`

---

## 二、日志长这样

```
2026-12-04 08:00:20.000 INFO  [http-nio-8080-exec-3] c.e.demo.OrderController - 创建订单 orderId=5003 amount=199
2026-12-04 08:01:36.000 WARN  [http-nio-8080-exec-4] c.e.demo.OrderService - 库存不足 orderId=5005 skuId=103
2026-12-04 08:01:12.000 ERROR [http-nio-8080-exec-1] c.e.demo.OrderService - 扣减库存失败 orderId=5001
```

| 位置 | 内容 |
|---|---|
| 第 1、2 列 | 日期 时间 |
| 第 3 列 | 级别（INFO / WARN / ERROR） |
| 第 4 列 | 线程名 |
| 第 5 列 | 类名 |
| `- ` 之后 | **真正的消息** |

---

## 三、五个核心命令

### 1. `head` / `tail` —— 看头、看尾

```bash
head -5 app.log        # 前 5 行
tail -20 app.log       # 最后 20 行
tail -f app.log        # 实时跟踪（新日志会滚出来），Ctrl+C 退出
```

**为什么用 tail**：日志文件几万行，`cat` 会把终端刷爆。**看最新的永远用 `tail`。**

---

### 2. `grep` —— 搜索（最重要的一个）

```bash
grep "ERROR" app.log              # 所有错误行
grep -c "ERROR" app.log           # 只数有多少条
grep -n "ERROR" app.log           # 带行号
grep -v "INFO" app.log            # 取反：不要 INFO 的行
grep "orderId=5003" app.log       # 找某个订单的所有日志
grep "10:3" app.log               # 找 10 点 30-39 分的日志
```

**面试高频**：`grep -c` 和 `grep -v` 很多人不知道。

---

### 3. `wc -l` —— 数行数

```bash
wc -l app.log                     # 文件一共多少行
grep "ERROR" app.log | wc -l      # 错误一共多少条
```

---

### 4. `sort | uniq -c | sort -rn` —— 统计 Top N

**这是查日志最值钱的一招。**

```bash
# 统计每类错误出现了多少次，从多到少排
grep "ERROR" app.log | sed 's/.* - //' | sort | uniq -c | sort -rn | head -5
```

拆开看：

| 步骤 | 干什么 |
|---|---|
| `grep "ERROR"` | 先筛出错误行 |
| `sed 's/.* - //'` | 把 `- ` 前面的东西全删掉，只留消息 |
| `sort` | 排序（uniq 要求先排序） |
| `uniq -c` | 相邻的重复行合并，并计数 |
| `sort -rn` | 按数字倒序（`-r` 反序，`-n` 按数值） |
| `head -5` | 只看前 5 |

**输出：**

```
     11 订单状态异常 orderId=5002 当前状态=已取消
     11 用户不存在 userId=1001
      9 调用支付网关超时 orderId=5003 耗时=30001ms
```

---

### 5. `find` —— 找文件

```bash
find . -name "*.log"              # 当前目录下所有 .log
find . -name "*.log" -size +1M    # 大于 1MB 的
```

**场景**：不知道日志在哪，先用 find 找。

---

## 四、五道练习

**① 看最后 20 行**

```bash
tail -20 app.log
```

**② 数一数有多少条 ERROR**

```bash
grep "ERROR" app.log | wc -l
```

**③ 找出 10 点这一小时（10:00–10:59）的日志**



```bash
grep "2026-12-04 10:" app.log
```

**④ 统计最常见的 5 类错误**

```bash
grep ERROR app.log | sed 's/.* - //' | sort | uniq -c | sort -rn | head -5
```

**⑤ 找出 orderId=5003 的所有日志**

```bash
grep orderId=5003 app.log
```

---

## 五、附录：常用命令速查

### 看文件

| 命令 | 作用 |
|---|---|
| `cat file` | 全部打印（小文件才用） |
| `head -n 10 file` | 前 10 行 |
| `tail -n 10 file` | 后 10 行 |
| `tail -f file` | 实时跟踪 |
| `less file` | 分页看（`q` 退出，`/关键词` 搜索） |

### 文件与目录

| 命令 | 作用 |
|---|---|
| `ls -l` | 详细信息（权限、大小、时间） |
| `ls -lh` | 大小带单位（K/M/G） |
| `cd /path` | 切换目录 |
| `pwd` | 当前路径 |
| `du -sh dir` | 目录总大小 |
| `df -h` | 磁盘使用情况 |

### 权限

| 命令 | 作用 |
|---|---|
| `chmod 755 file` | 所有者 rwx，其他人 r-x |
| `chmod +x file` | 加执行权限 |
| `ls -l` 第 1 列 | `-rwxr-xr-x` = 类型 + 权限 |

**755 怎么读：**

```
7 = rwx（读4 + 写2 + 执行1）
5 = r-x（读4 + 执行1）
```

### 进程与端口

| 命令 | 作用 |
|---|---|
| `ps -ef \| grep java` | 找 java 进程 |
| `ps aux` | 所有进程 |
| `kill -9 PID` | 强杀进程 |
| `netstat -anp \| grep 8080` | 看 8080 端口被谁占用 |
| `top` | 实时看 CPU/内存（`q` 退出） |

### 系统

| 命令 | 作用 |
|---|---|
| `free -h` | 内存使用 |
| `uptime` | 运行时长 + 负载 |
| `uname -a` | 系统信息 |
