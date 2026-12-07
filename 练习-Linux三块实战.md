# 练习：Linux 权限 · 进程 · 端口（实战版）

> 环境：**Windows PowerShell**（不是 Git Bash）
> 因为 Windows 上 chmod 无效、ps 看不到别的进程，所以用 Windows 的真实命令练。

---

# 第一部分：权限（10 分钟）

> ⚠️ Git Bash 在 Windows 上 `chmod` 不生效（NTFS 不认 Unix 权限位）。
> 所以这部分**只练“读”，不练“改”**——面试问的也是“755 是什么意思”。

## 换算表

```
r = 4    w = 2    x = 1    - = 0
```

## 六道题（写出数字 + 回答“谁能改”）

**1.** `-rwxr-xr-x`

- 数字：755
- 谁能写（改）这个文件：所有者

**2.** `-rw-r--r--`

- 数字：644
- 同组的人能改吗：不能

**3.** `-rw-------`

- 数字：600
- 这种权限一般用在哪：规则文档，条款
**4.** `drwxr-xr-x`

- 这是文件还是目录：目录
- 数字：755

**5.** 需求：**所有用户都能执行，但只有所有者能修改**

- 应该用什么数字：755

**6.** `-rw-rw-r--`

- 数字：664
- 谁不能写：其他人

---

# 第二部分：进程 + 端口实战（20 分钟，核心）

> **这是面试最常问的场景：「端口被占用怎么办」。**
> 下面 5 步，每一步的输出都要看。

## 准备

**开两个 PowerShell 窗口**（一个跑服务，一个做排查）。

或者用 PyCharm 的 Terminal 开两个标签页。

---

## 第 1 步：启动一个占端口的服务

在**窗口 A** 里敲：

```powershell
cd C:\Users\sxzxo\Desktop\测试学习
.\.venv\Scripts\python.exe -m http.server 9999
```

**会显示：**

```
Serving HTTP on :: port 9999 (http://[::]:9999/) ...
```

**光标停住了，不会返回**——这是正常的，服务在运行。**这个窗口别关。**

---

## 第 2 步：查端口 9999 被谁占用

在**窗口 B** 里敲：

```powershell
netstat -ano | findstr :9999
```

**期望输出（格式）：**

```
  TCP    0.0.0.0:9999    0.0.0.0:0    LISTENING    12345
                                                    ↑
                                                  这是 PID
```

**记下这个 PID：26892**

---

## 第 3 步：用 PID 查是什么程序

```powershell
tasklist | findstr <把上一步的PID填这里>
```

**期望输出：**

```
python.exe    12345 Console    1    30,000 K
```

**看到 `python.exe`，说明确认是我们起的服务。**

---

## 第 4 步：杀掉它

```powershell
taskkill /PID <PID> /F
```

**期望输出：**

```
成功: 已终止 PID 为 12345 的进程。
```

（窗口 A 里那个 http.server 也会自动退出）

---

## 第 5 步：再查一次，确认端口释放

```powershell
netstat -ano | findstr :9999


**期望：什么都不输出。**

> **为什么“什么都不输出”是好结果？**
> 因为 findstr 没找到匹配 → 说明没有进程占用 9999 了。

---

## 五步都做完，回答三个问题

**① 第 2 步的输出里，哪一列是 PID？**第五列

**② 如果第 3 步查到占用端口的是 `java.exe`，你该直接 `taskkill /F` 吗？为什么？**“不会直接杀。先确认是哪个服务、有没有在用、能不能重启。如果确认是僵尸进程或者可以安全重启，才 kill。”

**③ 第 5 步“什么都不输出”，为什么是好结果？**有输出但看不懂

---

# 第三部分：进程基础（10 分钟）

## 1. 看所有 python 进程

```powershell
tasklist | findstr python
```

**输出列含义：**

```
Image Name     PID Session Name    Session#    Mem Usage
python.exe    12345 Console               1    30,000 K
   ↑            ↑                              ↑
程序名      进程号                      内存占用
```

## 2. 看看你现在开了多少个程序

```powershell
tasklist | Measure-Object -Line
```

## 3. 找占内存最多的 5 个进程

```powershell
tasklist | Sort-Object { [int]($_ -split '\s+')[-1] -replace ',','' } -Descending | Select-Object -First 5
```

> 这条看不懂没关系，**能跑就行**——它练的是“用 sort 排序”的思路。

---

# 自查清单

- [√] 6 道权限题都写了数字
- [√] 端口 9999 的五步全跑通
- [√] 三个问题都答了
- [√] 知道 `netstat` 最后一列是 PID
- [√] 知道 `taskkill /F` 是强杀
