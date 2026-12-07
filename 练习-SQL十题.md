# 练习：SQL 十题

> 表结构见下。用 `q.py` 跑查询：
> ```
> .venv\Scripts\python.exe q.py "SELECT * FROM users"
> ```

---

## 表结构

**users（6 行）**

| 字段 | 类型 | 说明 |
|---|---|---|
| id | INTEGER | 主键 |
| name | TEXT | 姓名 |
| city | TEXT | 城市 |
| level | TEXT | 普通 / VIP |
| status | TEXT | 正常 / 禁用 |

**orders（7 行）**

| 字段 | 类型 | 说明 |
|---|---|---|
| id | INTEGER | 主键 |
| user_id | INTEGER | 关联 users.id |
| amount | REAL | 金额 |
| status | TEXT | 待付款 / 已支付 / 已取消 |
| created_at | TEXT | 下单日期 |

---

## 十道题（从易到难）

### 第一组：where（4 题）

**1.** 查所有用户 select * from users 

**2.** 查所有北京的用户 SELECT * FROM users WHERE city = '北京'

**3.** 查所有 VIP 且状态为「正常」的用户 SELECT * FROM users WHERE level = 'VIP' AND status = '正常'

**4.** 查金额大于 100 的订单 SELECT * FROM orders WHERE amount > 100

---

### 第二组：聚合 + group by（3 题）

**5.** 每个城市有几个用户？select city,count(*) from users group by city

> 提示：`GROUP BY city`

**6.** 每个用户有几笔订单？select user_id,count(*) from orders group by user_id

> 提示：按 `user_id` 分组，用 `COUNT(*)`

**7.** 每个用户的订单总金额是多少？

```sql
SELECT user_id, SUM(amount)
FROM orders
WHERE status = '已支付'
GROUP BY user_id
```

> 提示：`SUM(amount)`；如果只想算「已支付」的，加 `WHERE status='已支付'`

---

### 第三组：多表 JOIN（3 题）

**8.** 查每一笔订单，显示：订单 id、金额、下单人的姓名 select o.id,o.amount,u.name from orders o join users u on o.user_id = u.id

> 提示：`orders JOIN users ON orders.user_id = users.id`

**9.** 查**从没下过单**的用户

```sql
SELECT u.name
FROM users u
LEFT JOIN orders o ON u.id = o.user_id
WHERE o.id IS NULL
```

> 提示：两种写法——`LEFT JOIN ... WHERE orders.id IS NULL`，或者 `NOT IN (SELECT user_id FROM orders)`

**10.** 查订单总金额最高的用户，显示姓名和总金额

```sql
SELECT u.name, SUM(o.amount) AS 总金额
FROM users u
JOIN orders o ON u.id = o.user_id
GROUP BY u.id, u.name
ORDER BY 总金额 DESC
LIMIT 1
```

> 提示：先 `JOIN` 再 `GROUP BY`，最后 `ORDER BY ... DESC LIMIT 1`

---

## 做完之后

把 10 条 SQL 发我，我逐个看。

**特别留意第 9 题**——很多人只会用 `IN`，但真实工作里“找出没有关联数据的记录”是个高频需求（比如：找出没登录过的用户、没被使用过的优惠券）。

---

## 参考答案（卡住 5 分钟以上再看）

<details>
<summary>点开看答案</summary>

```sql
-- 1
SELECT * FROM users;

-- 2
SELECT * FROM users WHERE city = '北京';

-- 3
SELECT * FROM users WHERE level = 'VIP' AND status = '正常';

-- 4
SELECT * FROM orders WHERE amount > 100;

-- 5
SELECT city, COUNT(*) AS 用户数 FROM users GROUP BY city;

-- 6
SELECT user_id, COUNT(*) AS 订单数 FROM orders GROUP BY user_id;

-- 7
SELECT user_id, SUM(amount) AS 总金额
FROM orders
WHERE status = '已支付'
GROUP BY user_id;

-- 8
SELECT o.id, o.amount, u.name
FROM orders o
JOIN users u ON o.user_id = u.id;

-- 9
SELECT u.*
FROM users u
LEFT JOIN orders o ON u.id = o.user_id
WHERE o.id IS NULL;

-- 10
SELECT u.name, SUM(o.amount) AS 总金额
FROM users u
JOIN orders o ON u.id = o.user_id
GROUP BY u.id, u.name
ORDER BY 总金额 DESC
LIMIT 1;
```

</details>
