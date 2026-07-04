# 附录 A Python 常用语法速查

> 这一份是"翻得最多"的一份。建议把它打印出来贴在显示器边上，或者收藏到浏览器的书签栏。第 4 章讲过的语法这里再"以表格化"的形式总结一遍，方便你忘了的时候直接查。

---

## A.1 变量与基本类型

### A.1.1 数字

```python
# 整数
x = 10
x = int("100")           # 字符串 → 整数
x = int(3.9)             # 浮点 → 整数（截断，= 3）

# 浮点
y = 3.14
y = float("2.5")         # 字符串 → 浮点

# 复数（量化里基本用不到，但偶尔会遇到）
z = 1 + 2j

# 布尔（True / False，注意大写）
flag = True
```

### A.1.2 字符串

```python
s = "hello"
s = 'hello'             # 单引号双引号都行
s = """多行
字符串"""               # 三个引号可以跨行

# 拼接
s = "Hello" + " " + "World"        # 拼接
s = f"今日收益 {ret*100:.2f}%"     # f-string（最常用）
s = "价格: %.2f" % price           # % 格式化（老式）

# 切片
s[0]            # 第一个字符
s[-1]           # 最后一个字符
s[1:4]          # 索引 1 到 3（左闭右开）
s[::-1]         # 反转

# 常用方法
s.upper()                          # 转大写
s.lower()                          # 转小写
s.strip()                          # 去首尾空白
s.replace("a", "b")                # 替换
s.split(",")                       # 按分隔符切分（返回列表）
",".join(["a", "b", "c"])          # 用分隔符拼接（列表 → 字符串）
s.startswith("600")                # 是否以某字符串开头
s.endswith(".csv")                 # 是否以某字符串结尾
```

### A.1.3 布尔运算

```python
a and b          # 逻辑与
a or  b          # 逻辑或
not a            # 逻辑非

# 真值判定
# 以下都为 False：0, 0.0, "", [], {}, None, False
# 其余都为 True

# 三元表达式
result = "涨" if ret > 0 else "跌"
```

### A.1.4 类型转换

```python
int(x)        # 转为整数
float(x)      # 转为浮点
str(x)        # 转为字符串
bool(x)       # 转为布尔
list(x)       # 转为列表
dict(x)       # 转为字典
type(x)       # 查看类型
```

---

## A.2 容器：list / tuple / dict / set

### A.2.1 list（列表，最常用）

```python
lst = [1, 2, 3, "a", "b"]
lst = list(range(5))                # [0, 1, 2, 3, 4]

# 增删
lst.append(4)                       # 末尾追加
lst.insert(1, 99)                   # 在索引 1 插入
lst.extend([5, 6])                  # 末尾追加另一个列表
lst.remove("a")                     # 删除第一个匹配项
lst.pop()                           # 弹出末尾元素
lst.pop(0)                          # 弹出索引 0
del lst[1]                          # 按索引删除
lst.clear()                         # 清空

# 查询
lst.index("a")                      # 找索引（找不到会报错）
"a" in lst                          # 是否包含
lst.count("a")                      # 出现次数

# 排序
lst.sort()                          # 原地升序
lst.sort(reverse=True)              # 降序
sorted(lst)                         # 不改变原列表，返回新列表
lst.reverse()                       # 反转

# 切片（最常用操作之一）
lst[0]                              # 第一个
lst[-1]                             # 最后一个
lst[1:4]                            # 索引 1 到 3
lst[:3]                             # 索引 0 到 2
lst[3:]                             # 索引 3 到末尾
lst[::2]                            # 每隔一个取一个
lst[::-1]                           # 反转

# 推导式（量化里 80% 的列表都可以用这个写）
prices = [10, 20, 30]
doubles = [p * 2 for p in prices]                   # [20, 40, 60]
pe = [p / e for p, e in zip(prices, [1, 2, 3])]     # [10, 10, 10]
high = [p for p in prices if p > 15]                # [20, 30]
```

### A.2.2 tuple（元组，不可变）

```python
t = (1, 2, 3)
t = 1, 2, 3                         # 可以省略括号
t = (1,)                            # 单元素要加逗号

# 解包（量化里超常用）
date, open, high, low, close, vol = ("2024-01-01", 10, 11, 9, 10.5, 1000)
a, b = b, a                         # 经典交换

# 不可变
# t[0] = 99        # 报错
```

### A.2.3 dict（字典，键值对）

```python
d = {"name": "茅台", "code": "600519", "price": 1500}
d = dict(name="茅台", code="600519", price=1500)

# 增删改查
d["volume"] = 1000                  # 新增 / 修改
d.get("pe", 0)                      # 取值，找不到返回默认值（最常用）
d.setdefault("pe", 0)               # 不存在则设默认值
del d["volume"]                     # 删除
"price" in d                        # 是否包含键
d.pop("price", None)                # 弹出并返回值

# 遍历
for k in d:                         # 遍历键
    print(k, d[k])

for k, v in d.items():              # 同时遍历键值（最常用）
    print(k, v)

for v in d.values():                # 遍历值
    print(v)

# 字典推导式
square = {x: x**2 for x in range(5)}        # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# 量化里最常用的两种结构
position = {"code": "600519", "shares": 100, "cost": 1500.0}
config = {
    "symbol": "510300",
    "start_date": "20200101",
    "end_date": "20241231",
}
```

### A.2.4 set（集合，去重 + 集合运算）

```python
s = {1, 2, 3}
s = set([1, 2, 3, 2, 1])           # 重复元素会被去重 → {1, 2, 3}

# 集合运算（量化里用于求交集、并集）
a & b            # 交集
a | b            # 并集
a - b            # 差集（a 有但 b 没有）

# 量化场景：找出当日有信号的股票里"持仓里的"那批
today_signals = {"600519", "000001", "601318"}
held = {"600519", "000002"}
to_trade = today_signals & held       # {"600519"}
```

---

## A.3 流程控制

### A.3.1 条件（if / elif / else）

```python
if ret > 0.05:
    print("大涨")
elif ret > 0:
    print("小涨")
elif ret == 0:
    print("平盘")
else:
    print("跌")

# 多条件
if ret > 0.05 and volume > 1e6:
    print("放量上涨")

if ret > 0 or pe < 10:
    print("满足其一")

if symbol not in blacklist:
    print("可交易")
```

### A.3.2 循环（for / while）

```python
# for 遍历列表
for symbol in ["600519", "000001", "601318"]:
    print(symbol)

# for 遍历字典
for date, price in price_dict.items():
    print(date, price)

# for + range
for i in range(10):                 # 0 到 9
    print(i)
for i in range(1, 11):              # 1 到 10
    print(i)
for i in range(0, 30, 3):           # 0, 3, 6, ..., 27
    print(i)

# enumerate：拿到索引和元素（量化里超常用）
for i, bar in enumerate(bars):
    if i >= 20:                     # 前 20 天均线算不出来
        break
    print(i, bar)

# while
n = 0
while n < 5:
    print(n)
    n += 1

# continue / break
for x in prices:
    if x is None:                   # 跳过缺失值
        continue
    if x > 100:                     # 超过 100 退出
        break
```

---

## A.4 函数

### A.4.1 定义与调用

```python
# 简单定义
def hello(name):
    return f"Hello, {name}"

hello("小王")                        # → "Hello, 小王"

# 默认参数
def ma(prices, n=5):
    return sum(prices[-n:]) / n

ma(prices, 20)                      # n = 20
ma(prices)                          # n = 5（默认）

# 关键字参数（可读性更强，量化里推荐这么写）
ma(prices=prices, n=20)
```

### A.4.2 多返回值

```python
def calc_metrics(equity):
    annual = 0.15
    sharpe = 1.2
    max_dd = -0.10
    return annual, sharpe, max_dd

annual, sharpe, max_dd = calc_metrics(equity)         # 元组解包
```

### A.4.3 *args / **kwargs

```python
# *args：可变位置参数（元组）
def avg(*args):
    return sum(args) / len(args)

avg(10, 20, 30)                     # 20.0

# **kwargs：可变关键字参数（字典）
def strategy(symbol, **kwargs):
    print(f"交易 {symbol}, 参数 {kwargs}")

strategy("600519", n=20, stop_loss=0.05)
# → 交易 600519, 参数 {'n': 20, 'stop_loss': 0.05}
```

### A.4.4 lambda（匿名函数）

```python
# 用法：lambda 参数: 表达式
square = lambda x: x ** 2
square(3)                           # 9

# 量化里最常见：和 sorted / map / filter 配合
prices = [("600519", 1500), ("000001", 12), ("601318", 20)]
sorted(prices, key=lambda p: p[1])   # 按价格升序
```

### A.4.5 装饰器（量化框架里常见）

```python
import functools
import time

def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        print(f"{func.__name__} 耗时 {time.time() - start:.2f}s")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(1)

slow_function()      # → slow_function 耗时 1.00s
```

---

## A.5 类与对象

### A.5.1 类的基本写法

```python
class Strategy:
    """双均线策略"""

    def __init__(self, short=5, long=20):     # 构造方法
        self.short = short
        self.long = long
        self.position = 0                     # 实例变量

    def calc_ma(self, prices):                # 实例方法
        ma_short = sum(prices[-self.short:]) / self.short
        ma_long = sum(prices[-self.long:]) / self.long
        return ma_short, ma_long

    def signal(self, prices):
        ma_short, ma_long = self.calc_ma(prices)
        if ma_short > ma_long:
            return "buy"
        elif ma_short < ma_long:
            return "sell"
        else:
            return "hold"


# 使用
s = Strategy(short=5, long=20)
print(s.signal(prices))                       # 'buy' / 'sell' / 'hold'
```

### A.5.2 继承

```python
class AtrStrategy(Strategy):                  # 继承自 Strategy
    """带 ATR 止损的双均线"""

    def __init__(self, short=5, long=20, atr_mult=2):
        super().__init__(short, long)         # 调用父类构造
        self.atr_mult = atr_mult

    # 重写父类方法
    def signal(self, prices, atr):
        base_signal = super().signal(prices)  # 调用父类方法
        if base_signal == "buy" and atr > 5:
            return "hold"                     # 波动太大不开仓
        return base_signal
```

### A.5.3 量化里最常用的几个"魔改点"

```python
# __repr__：debug 时打印更好看
class Trade:
    def __init__(self, date, side, price, shares):
        self.date = date
        self.side = side
        self.price = price
        self.shares = shares

    def __repr__(self):
        return f"Trade({self.date}, {self.side}, {self.price}, {self.shares})"

t = Trade("2024-01-02", "buy", 1500, 100)
print(t)                                     # 完整输出

# __eq__ / __lt__：让对象能比较
class Signal:
    def __init__(self, strength):
        self.strength = strength

    def __lt__(self, other):
        return self.strength < other.strength

# __len__ / __getitem__：让对象像列表一样用
class EquityCurve:
    def __init__(self, values):
        self.values = values

    def __len__(self):
        return len(self.values)

    def __getitem__(self, i):
        return self.values[i]

ec = EquityCurve([100, 102, 105])
print(len(ec))                               # 3
print(ec[-1])                                # 105
```

---

## A.6 异常处理

### A.6.1 try / except

```python
try:
    price = float(input("请输入价格: "))
except ValueError:
    print("不是合法数字")
except Exception as e:                       # 兜底
    print(f"其他错误: {e}")
else:                                         # 没出错时执行
    print(f"价格是 {price}")
finally:                                     # 无论如何都执行
    print("结束")
```

### A.6.2 主动抛错

```python
if price <= 0:
    raise ValueError("价格必须为正")

if shares < 100:
    raise Exception("至少买 1 手")
```

### A.6.3 自定义异常

```python
class RiskLimitError(Exception):
    """触及风控上限"""
    pass

if drawdown < -0.15:
    raise RiskLimitError(f"回撤 {drawdown:.1%} 超过 -15%")
```

### A.6.4 量化里的常用模式

```python
def calc_position(capital, price, stop_price):
    try:
        risk_amount = capital * 0.01
        per_share_risk = abs(price - stop_price)
        if per_share_risk <= 0:
            return 0
        return int(risk_amount / per_share_risk / 100) * 100
    except ZeroDivisionError:
        return 0
    except Exception as e:
        log.error(f"算仓位失败: {e}")
        return 0
```

---

## A.7 文件与 IO

### A.7.1 读 CSV（量化最常用）

```python
import pandas as pd

# 从 CSV 读
df = pd.read_csv("prices.csv")
df = pd.read_csv("prices.csv", index_col="date", parse_dates=["date"])
df = pd.read_csv("prices.csv", encoding="gbk")          # 中文编码

# 写 CSV
df.to_csv("prices.csv", index=False)
df.to_csv("prices.csv", index=False, encoding="utf-8-sig")    # Windows Excel 友好
```

### A.7.2 读 / 写 Parquet（量化推荐格式）

```python
df = pd.read_parquet("prices.parquet")
df.to_parquet("prices.parquet")
```

### A.7.3 文本文件

```python
# 读
with open("log.txt", "r", encoding="utf-8") as f:
    content = f.read()                       # 全部读入
    line = f.readline()                      # 读一行
    lines = f.readlines()                    # 读到列表

# 写
with open("log.txt", "w", encoding="utf-8") as f:
    f.write("Hello\n")                       # 覆盖写
    f.writelines(["a\n", "b\n"])

# 关键：`with` 语句自动 close 文件，不用手动 close
```

### A.7.4 JSON

```python
import json

# 读
with open("config.json", "r", encoding="utf-8") as f:
    config = json.load(f)

# 写
config = {"symbol": "600519", "n": 20}
with open("config.json", "w", encoding="utf-8") as f:
    json.dump(config, f, indent=2, ensure_ascii=False)
```

### A.7.5 Pickle（Python 自家序列化）

```python
import pickle

# 存任意 Python 对象
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

# 读
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

# 警告：不要 pickle 不可信来源的文件，可能执行恶意代码
```

---

## A.8 常用库速查

### A.8.1 NumPy

```python
import numpy as np

a = np.array([1, 2, 3, 4, 5])
a = np.arange(10)                            # 0 到 9
a = np.linspace(0, 1, 11)                    # 0, 0.1, ..., 1.0
a = np.zeros(10)                             # 全 0
a = np.ones(10)                              # 全 1
a = np.random.randn(1000)                    # 1000 个标准正态

# 运算（量化里 80% 时间都在写这些）
a.mean()                                     # 均值
a.std()                                      # 标准差
a.sum()                                      # 求和
a.min() / a.max()                            # 最值
a.cumsum()                                   # 累计和
np.diff(a)                                   # 一阶差分
a.reshape(5, 2)                              # 变形
a[a > 0]                                     # 布尔索引
np.where(a > 0, 1, -1)                       # 条件赋值
```

### A.8.2 Pandas

```python
import pandas as pd

# 两种核心结构
s = pd.Series([1, 2, 3], index=["a", "b", "c"])         # 一维带索引
df = pd.DataFrame({"price": [1, 2, 3], "vol": [4, 5, 6]})   # 二维表格

# 读 / 取
df["price"]                                # 取一列（返回 Series）
df[["price", "vol"]]                       # 取多列
df.loc["2024-01-02"]                       # 按标签取
df.iloc[0]                                 # 按位置取
df[df["price"] > 1]                        # 条件过滤
df.query("price > 1 & vol > 4")            # 查询表达式

# 算
df["ret"] = df["price"].pct_change()       # 收益率
df["ma5"] = df["price"].rolling(5).mean()  # 5 日均线
df["vol_ma"] = df["vol"].rolling(20).mean()

# 重塑
df.pivot(index="date", columns="symbol", values="price")   # 长表转宽表
df.melt(id_vars=["date"], var_name="symbol")               # 宽表转长表
df.merge(df2, on="date")                                   # 合并
df.groupby("symbol").mean()                                # 分组聚合

# 缺失值
df.dropna()                                # 丢缺失
df.fillna(0)                               # 填 0
df.fillna(method="ffill")                  # 前向填充
df.isnull()                                # 缺失判定
```

### A.8.3 Matplotlib

```python
import matplotlib.pyplot as plt

plt.plot(df["price"])                      # 折线图
plt.bar(df.index, df["vol"])               # 柱状图
plt.scatter(df["ret"], df["next_ret"])     # 散点图
plt.hist(df["ret"], bins=50)               # 直方图

plt.title("价格曲线")
plt.xlabel("日期")
plt.ylabel("价格")
plt.legend(["价格"])
plt.grid(True)
plt.show()                                 # 渲染（在脚本里调用）
```

### A.8.4 其他常用库速记

```python
# 数据获取
import akshare as ak
df = ak.stock_zh_a_hist(symbol="000001", period="daily",
                        start_date="20200101", end_date="20241231",
                        adjust="qfq")

# 数值计算
import numpy as np
import scipy.stats as stats                # 正态性检验等
from scipy.optimize import minimize        # 优化（组合权重）

# 回测框架
import backtrader as bt

# LLM
import openai                              # 调 ChatGPT

# 时间
from datetime import datetime, timedelta

# 路径
from pathlib import Path
p = Path("data/600519.csv")

# 系统
import os
import sys
import time
import psutil                              # 系统监控
```

---

## A.9 实战代码片段

### A.9.1 双均线信号（一行版）

```python
signals = np.where(df["ma5"] > df["ma20"], 1,
          np.where(df["ma5"] < df["ma20"], -1, 0))
df["signal"] = signals
```

### A.9.2 算最大回撤

```python
def max_drawdown(equity):
    cummax = equity.cummax()
    drawdown = (equity - cummax) / cummax
    return drawdown.min()

print(f"最大回撤: {max_drawdown(df['equity']):.2%}")
```

### A.9.3 算夏普比率

```python
def sharpe(returns, rf=0.025, periods=252):
    excess = returns - rf / periods
    return excess.mean() / excess.std() * np.sqrt(periods)
```

### A.9.4 简单回测循环

```python
def backtest(prices, signals, init_cap=1e6, fee=0.00015):
    cash = init_cap
    pos = 0
    equity = []

    for price, sig in zip(prices, signals):
        if sig == 1 and cash > 0:                                    # 买
            shares = int(cash * 0.9 / price / 100) * 100
            cash -= shares * price * (1 + fee)
            pos = shares
        elif sig == -1 and pos > 0:                                  # 卖
            cash += pos * price * (1 - fee)
            pos = 0
        equity.append(cash + pos * price)

    return pd.Series(equity)
```

### A.9.5 数据下到本地 CSV

```python
import os
from pathlib import Path

Path("data").mkdir(exist_ok=True)

for symbol in ["000001", "600519", "601318"]:
    df = ak.stock_zh_a_hist(symbol=symbol, period="daily",
                            start_date="20200101", end_date="20241231",
                            adjust="qfq")
    df.to_csv(f"data/{symbol}.csv", index=False)
    print(f"{symbol} 写入完成")
```

---

## A.10 性能与工程要点

### A.10.1 向量化 vs 循环

```python
# 慢（Python 循环）
result = []
for p in prices:
    result.append(p * 2)

# 快（向量化，10-100 倍）
result = [p * 2 for p in prices]
result = np.array(prices) * 2
```

### A.10.2 缓存常用数据

```python
import functools

@functools.lru_cache(maxsize=128)
def load_data(symbol):
    return pd.read_csv(f"data/{symbol}.csv")

# 同样的 symbol 只读一次文件，第二次直接用缓存
df1 = load_data("600519")
df2 = load_data("600519")                  # 命中缓存，不读文件
```

### A.10.3 类型提示（推荐写）

```python
from typing import List, Dict, Optional
import pandas as pd

def calc_ma(prices: List[float], n: int = 5) -> float:
    """算 n 日均线（简单平均）"""
    if n <= 0:
        raise ValueError("n 必须大于 0")
    return sum(prices[-n:]) / n


def load_df(path: str) -> Optional[pd.DataFrame]:
    """读 DataFrame，文件不存在返回 None"""
    try:
        return pd.read_csv(path)
    except FileNotFoundError:
        return None
```

### A.10.4 日志（生产必备）

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

log = logging.getLogger(__name__)

log.info("策略启动")
log.warning("波动率异常")
log.error("下单失败")
```

### A.10.5 配置化（不放死数字）

```python
# config.py
SYMBOL = "510300"
START = "20180101"
END = "20241231"
INIT_CAPITAL = 1_000_000
COMMISSION = 0.00015
SHORT = 5
LONG = 20

# main.py
from config import *
import backtrader as bt

class DualMA(bt.Strategy):
    params = (("short", SHORT), ("long", LONG))

    def next(self):
        if self.crossover > 0 and not self.position:
            self.buy()
        elif self.crossover < 0:
            self.sell()
```

---

## A.11 易踩的坑

### A.11.1 缩进错

```python
# 错
if x > 0:
print("正")                # ❌ IndentationError

# 对
if x > 0:
    print("正")
```

### A.11.2 引用 vs 复制

```python
a = [1, 2, 3]
b = a                                  # 同一对象，a 改 b 也改
b.append(4)
print(a)                               # [1, 2, 3, 4]

# 想要独立副本
b = a.copy()
b = list(a)
b = a[:]

# numpy
b = a.copy()                           # np.ndarray
b = a.copy(deep=True)
```

### A.11.3 浮点精度

```python
0.1 + 0.2                              # 0.30000000000000004（不是 0.3）

# 金融场景用 Decimal 更安全
from decimal import Decimal
Decimal("0.1") + Decimal("0.2")        # Decimal('0.3')

# 或者用 round
round(0.1 + 0.2, 2)                    # 0.3
```

### A.11.4 默认参数陷阱

```python
def add(item, lst=[]):                 # ⚠️ 默认值在函数定义时只算一次
    lst.append(item)
    return lst

add(1)                                  # [1]
add(2)                                  # [1, 2]，注意！

# 对的写法
def add(item, lst=None):
    if lst is None:
        lst = []
    lst.append(item)
    return lst
```

### A.11.5 不要在循环里读 DataFrame

```python
# 慢
for symbol in symbols:
    df = pd.read_csv(f"data/{symbol}.csv")     # 每次循环都读文件

# 快
dfs = {s: pd.read_csv(f"data/{s}.csv") for s in symbols}    # 一次性
```

### A.11.6 字符串拼接

```python
# 慢（循环里）
s = ""
for x in items:
    s += str(x)

# 快
",".join(str(x) for x in items)
```

---

## A.12 推荐配置

### A.12.1 Python 版本

| 版本 | 推荐度 |
|------|--------|
| 3.9 | ✓ 稳定 |
| 3.10 | ✓ 推荐（很多库兼容性最好） |
| 3.11 | ✓ 推荐（性能更好） |
| 3.12 | ⚠️ 部分库还没适配 |

### A.12.2 IDE 推荐

| IDE | 适合 |
|-----|------|
| **VS Code** | 通用、轻量、首推 |
| **PyCharm** | 工程项目、需要重构 |
| **Jupyter Notebook** | 探索性分析、教学 |
| **Spyder** | 学术风 |

### A.12.3 必备扩展（VS Code）

- Python
- Pylance
- Jupyter
- GitLens
- Black Formatter
- indent-rainbow

### A.12.4 常用 pip 命令

```bash
pip install pandas numpy matplotlib akshare ta-lib backtrader
pip install -U package-name                # 升级
pip list                                   # 看已装包
pip freeze > requirements.txt              # 导出依赖
pip install -r requirements.txt            # 安装依赖
```

---

## A.13 速查卡片（建议截图保存）

```text
+--------------------------------------------------+
|             Python 速查（量化常用）              |
+--------------------------------------------------+
| 数据结构                                          |
|   list: lst = [1,2,3]; lst[0]; lst.append(4)    |
|   tuple: t = (1,2); a, b = t                   |
|   dict: d = {"k": "v"}; d["k"]; d.get("k")     |
|   set: s = {1,2}; s & s2; s | s2                |
+--------------------------------------------------+
| 流程控制                                          |
|   if x: ...                                      |
|   for i in range(10): ...                       |
|   while x > 0: ...                              |
+--------------------------------------------------+
| 函数                                              |
|   def f(x): return x                            |
|   f = lambda x: x + 1                           |
|   f(*args, **kwargs)                            |
+--------------------------------------------------+
| 异常                                              |
|   try: ...                                      |
|   except Exception as e: ...                    |
|   raise ValueError()                            |
+--------------------------------------------------+
| 文件                                              |
|   with open("f", "r") as f: ...                |
|   df = pd.read_csv(f)                          |
|   df.to_csv(f, index=False)                    |
+--------------------------------------------------+
```

---

## A.14 一句话总结

**Python 的核心就三件事**：把数据放对容器、把逻辑写对函数、把异常兜底处理。剩下的一切——NumPy、Pandas、Backtrader — 都只是"这三件事的工程化封装"。

学 Python 不是为了"背完所有库"，而是为了"看到需求就能找出对应的工具"。
