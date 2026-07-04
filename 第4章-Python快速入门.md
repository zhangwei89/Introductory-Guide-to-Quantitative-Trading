# 第4章 Python 快速入门

> 本章目标：从零开始教 Python，让一个完全没写过代码的人能跑起程序。学完本章，你应该能独立写一个"行情查看脚本"，输入股票代码，输出最近 5 个交易日的行情。本章是后面所有"动手"环节的地基。


## 4.0 开场：小王卡在了第一步

上一章讲完，小王被夏普和卡玛的概念"扎到了"。他回家立刻打开电脑想算自己的"年化收益"，结果：

- 不知道 Python 怎么装
- 装完之后打开一个黑色窗口（终端），输入 `print("hello")`，按回车，居然真的输出了 hello
- 然后想算自己的年化收益，但不知道公式怎么"翻译"成代码
- 一行一行查博客，复制粘贴，3 小时过去了还没跑通

小王的问题不是"笨"，而是**没人给他一个"刚好够用"的入门路径**。

网上的 Python 教程要么太浅（教到 `print` 就结束），要么太深（上来就讲装饰器、生成器、异步）。**对量化入门来说，你需要的是"刚好够用"的 30% Python，不是"完整"的 100%。**

这一章，我们只讲量化里会用到的 Python 知识：

- 怎么装、怎么跑
- 变量、数据类型、控制流
- list / dict / tuple / set
- 函数、模块、虚拟环境

学完这些，你已经能看懂本书 80% 的代码了。剩下 20% 的高级语法，会在用到时再讲。


## 4.1 第一步：装 Python

### 4.1.1 推荐用 Anaconda

**Anaconda 是一个"全家桶"装法**，装一次，Python + 200 多个常用包 + Jupyter Notebook + VSCode 都有了。

**步骤（Windows / Mac 都一样）：**

1. 去 [anaconda.com](https://www.anaconda.com/download) 下载安装包。
2. 双击安装，全部"下一步"，**勾选"Add to PATH"**（Windows 必勾）。
3. 装完之后，打开"终端"（Windows 用 Anaconda Prompt，Mac 用 Terminal），输入：

```
python --version
```

如果看到 `Python 3.11.x`（或 3.10 / 3.12），就成功了。

### 4.1.2 编辑器：VSCode 或 Jupyter 二选一

| 编辑器 | 适合谁 | 优势 |
|，|，|，|
| **VSCode** | 想认真做项目的人 | 写大文件、补全强、调试好 |
| **Jupyter Notebook** | 想"一段一段跑"的人 | 可视化、文档和代码混在一起 |

**新手建议：先用 Jupyter 入门，再切到 VSCode 做项目。**

怎么开 Jupyter？终端输入：

```
jupyter notebook
```

会自动弹出一个浏览器页面，你可以新建一个 `.ipynb` 文件开始写代码。

### 4.1.3 第一个程序

```python
print("Hello, 量化！")
```

按 Shift + Enter，会看到输出：

```
Hello, 量化！
```

**恭喜你，你已经是"程序员"了。** 剩下 99% 的 Python 知识，都是这个 `print` 的延伸。


## 4.2 变量与数据类型

### 4.2.1 变量：贴标签

Python 里"变量"就是给一个值贴个标签。

```python
price = 30.5                  # 浮点数
symbol = "600036"             # 字符串
quantity = 100                # 整数
is_open = True                # 布尔值
```

**注意：** 字符串必须用引号（单引号或双引号都行）。

### 4.2.2 四则运算

```python
# 基本运算
total = 30.5 * 100            # 3050.0
profit = total - 3000         # 50.0
profit_rate = profit / 3000   # 0.0167（= 1.67%）

# 复合运算
price = 100
price = price * 1.10          # 涨 10%
price = price * (1 - 0.05)    # 跌 5%
```

### 4.2.3 字符串拼接与格式化

```python
symbol = "600036"
price = 30.5

# 方法 1：f-string（推荐，最直观）
msg = f"股票 {symbol} 当前价 {price}"
print(msg)  # "股票 600036 当前价 30.5"

# 方法 2：format
msg = "股票 {} 当前价 {}".format(symbol, price)

# 方法 3：拼接（不推荐，可读性差）
msg = "股票 " + symbol + " 当前价 " + str(price)
```

**f-string 是 Python 3.6+ 的写法，最简洁。** 本书所有示例都用 f-string。


## 4.3 控制流：if、for、while

### 4.3.1 if 条件判断

```python
price = 30.5
ma20 = 29.0

if price > ma20:
    print("价格在 20 日均线之上")
elif price < ma20:
    print("价格在 20 日均线之下")
else:
    print("价格等于 20 日均线")
```

**注意缩进**：Python 用 4 个空格（或 1 个 Tab）表示代码块。缩进错了，整个逻辑就错了。

### 4.3.2 for 循环

```python
# 遍历一个列表
prices = [29.5, 30.1, 30.8, 31.2, 30.5]

for p in prices:
    print(p)

# 遍历一个范围
for i in range(5):       # 0, 1, 2, 3, 4
    print(i)

# 同时拿到索引和值
for i, p in enumerate(prices):
    print(f"Day {i}: {p}")
```

### 4.3.3 while 循环

```python
# 简单 while
count = 0
while count < 3:
    print(f"第 {count + 1} 次")
    count += 1
```

### 4.3.4 break / continue

```python
# break: 跳出循环
for p in prices:
    if p > 31:
        print("突破 31 元！")
        break

# continue: 跳过本次
for p in prices:
    if p < 30:
        continue            # 价格低于 30 的不打印
    print(p)
```


## 4.4 数据结构：list、dict、tuple、set

这一节是量化代码里 90% 的数据结构。

### 4.4.1 list（列表）：最常用的"数组"

```python
prices = [29.5, 30.1, 30.8, 31.2, 30.5]

# 索引
print(prices[0])              # 29.5
print(prices[-1])             # 30.5（最后一个）
print(prices[1:3])            # [30.1, 30.8]（切片）

# 增删改
prices.append(31.0)           # 末尾添加
prices.insert(0, 28.0)        # 开头插入
prices.pop()                  # 删除最后一个
prices.remove(30.1)           # 删除指定值（只删第一个）

# 长度
print(len(prices))            # 5

# 排序
prices.sort()                 # 从小到大
prices.sort(reverse=True)     # 从大到小
```

**量化里最常用的 list 操作：**

- `prices[-n:]`：取最后 n 个元素（比如"最近 5 天"）
- `prices[-1]`：取最新一个值
- `len(prices)`：数据长度
- `min(prices) / max(prices)`：最大最小值

### 4.4.2 dict（字典）：键值对

```python
# 一只股票的所有信息
stock = {
    "symbol": "600036",
    "name": "招商银行",
    "price": 30.5,
    "volume": 1234567,
}

# 取值
print(stock["symbol"])        # "600036"
print(stock.get("name"))      # "招商银行"

# 安全取值（找不到返回 None）
print(stock.get("pe"))        # None

# 添加 / 修改
stock["pe"] = 6.5
stock["price"] = 31.0

# 遍历
for key, value in stock.items():
    print(f"{key}: {value}")
```

**量化里 dict 的常见用法：**

```python
# 持仓记录
positions = {
    "600036": 100,
    "000001": 200,
    "510300": 1000,
}

# 取持仓
shares = positions.get("600036", 0)   # 没有这个股票就返回 0

# 检查是否持仓
if "600036" in positions:
    print("持有招商银行")
```

### 4.4.3 tuple（元组）：不可变的 list

```python
# 元组不能修改
point = (10, 20)
print(point[0])              # 10

# 量化里用于"打包"多个值
data = ("600036", 30.5, 100)
symbol, price, qty = data    # 解包
print(symbol)                # "600036"
```

**为什么用 tuple？** 因为"不可变"意味着更安全。函数返回多个值时，常用 tuple。

### 4.4.4 set（集合）：去重

```python
# 持仓股票代码去重
holdings = {"600036", "000001", "510300", "600036"}
print(holdings)              # {"600036", "000001", "510300"}

# 集合运算
a = {1, 2, 3}
b = {2, 3, 4}
print(a & b)                 # {2, 3}（交集）
print(a | b)                 # {1, 2, 3, 4}（并集）
print(a - b)                 # {1}（差集）
```

**量化里 set 的用法不多**，但可以用来快速去重或判断"在不在某个集合里"。

### 4.4.5 数据结构选择速查

| 数据结构 | 用法 | 量化里的典型场景 |
|，|，|，|
| list | 顺序数据 | 价格序列、时间序列、收益率序列 |
| dict | 键值对 | 持仓、配置、参数表 |
| tuple | 不可变序列 | 函数返回值、多字段打包 |
| set | 去重 | 股票代码池、板块成分股 |


## 4.5 函数：把"重复动作"打包

### 4.5.1 第一个函数

```python
def greet(name):
    return f"Hello, {name}！"

print(greet("小王"))     # "Hello, 小王！"
```

`def` 是"定义函数"的意思。函数可以有参数，可以有返回值。

### 4.5.2 默认参数

```python
def moving_average(prices, n=5):
    """计算价格列表的最后 n 个元素的平均值"""
    return sum(prices[-n:]) / n

# 调用
ma5 = moving_average(prices)         # 默认 n=5
ma10 = moving_average(prices, 10)    # 指定 n=10
```

### 4.5.3 多个返回值

```python
def calc_metrics(prices):
    avg = sum(prices) / len(prices)
    high = max(prices)
    low = min(prices)
    return avg, high, low

avg, high, low = calc_metrics(prices)
print(f"均值 {avg}, 最高 {high}, 最低 {low}")
```

### 4.5.4 实战：一个完整的"双均线策略"函数

```python
def dual_ma_signal(prices, short=5, long=20):
    """
    输入: 价格列表
    输出: "buy" / "sell" / "hold"
    """
    if len(prices) < long:
        return "hold"  # 数据不够

    ma_short = sum(prices[-short:]) / short
    ma_long = sum(prices[-long:]) / long

    if ma_short > ma_long:
        return "buy"
    elif ma_short < ma_long:
        return "sell"
    else:
        return "hold"


# 测试
prices = [29.5, 30.1, 30.8, 31.2, 30.5,
          31.0, 31.5, 32.0, 31.8, 32.2,
          31.9, 32.5, 33.0, 32.8, 33.2,
          32.5, 33.5, 34.0, 33.8, 34.5,
          35.0]

print(dual_ma_signal(prices))   # 输出 buy / sell / hold
```

**这个函数和我们第 1 章末尾的代码是一样的，只是把"散落的代码"打包成了一个函数。** 反复用得到的东西，就该写成函数。

### 4.5.5 量化里的函数三大件

| 模式 | 作用 | 示例 |
|，|，|，|
| 数据处理函数 | 输入原始数据 → 输出清洗后数据 | `def clean_data(df)` |
| 信号函数 | 输入数据 → 输出买卖信号 | `def dual_ma_signal(prices)` |
| 评估函数 | 输入净值曲线 → 输出指标 | `def calc_sharpe(equity)` |

**整个量化代码几乎都是这三种函数的堆叠。**


## 4.6 模块与包：让代码可以"分文件"

### 4.6.1 什么是模块？

任何一个 `.py` 文件都是一个"模块"。你可以把函数放到一个文件里，再在另一个文件里"导入"。

**举个例子：**

`metrics.py`：

```python
def sharpe(returns, rf=0.025):
    annual_ret = (1 + returns).prod() ** (252 / len(returns)) - 1
    annual_vol = returns.std() * (252 ** 0.5)
    return (annual_ret - rf) / annual_vol

def max_drawdown(equity):
    cummax = equity.cummax()
    return ((equity - cummax) / cummax).min()
```

`main.py`：

```python
from metrics import sharpe, max_drawdown
# 或者
import metrics

# 用
print(metrics.sharpe(returns))
```

### 4.6.2 常用第三方包

量化里这几个包必装：

```bash
pip install numpy pandas matplotlib seaborn plotly akshare backtrader empyrical scipy scikit-learn
```

| 包 | 作用 |
|，|，|
| numpy | 数值计算、数组 |
| pandas | 数据表格（Series / DataFrame） |
| matplotlib / seaborn / plotly | 绘图 |
| akshare / tushare | A 股数据 |
| backtrader | 回测框架 |
| empyrical | 风险指标 |
| scipy | 科学计算 |
| scikit-learn | 机器学习 |

### 4.6.3 import 的三种写法

```python
# 写法 1：导入整个模块
import numpy as np
arr = np.array([1, 2, 3])

# 写法 2：导入特定函数
from numpy import array
arr = array([1, 2, 3])

# 写法 3：导入并起别名（最常用）
import pandas as pd
df = pd.DataFrame(...)
```

**建议：所有第三方包用别名（`np`、`pd`），自己的代码用 `from module import name`。**


## 4.7 虚拟环境：每个项目独立的"沙盒"

### 4.7.1 为什么要虚拟环境？

新手最容易踩的坑，**装了不同版本的包，互相冲突**。

- 项目 A 需要 pandas 1.5
- 项目 B 需要 pandas 2.0
- 同一个 Python 环境装不下两个版本 → 报错

**虚拟环境 = 每个项目独立的 Python 沙盒**。

### 4.7.2 用 conda 建虚拟环境

```bash
# 创建环境
conda create -n quant python=3.11

# 激活
conda activate quant

# 安装包
pip install pandas numpy akshare

# 退出
conda deactivate
```

激活后，终端前面会出现 `(quant)`，表示当前在 quant 环境里。

### 4.7.3 用 venv 建虚拟环境（更轻量）

```bash
# 创建
python -m venv myenv

# 激活（Windows）
myenv\Scripts\activate

# 激活（Mac / Linux）
source myenv/bin/activate
```

### 4.7.4 实战：建一个"量化专用"环境

```bash
conda create -n quant python=3.11
conda activate quant
pip install numpy pandas matplotlib seaborn plotly akshare tushare backtrader empyrical scipy scikit-learn jupyter
```

**以后所有量化工作，都在这个环境里做。** 不要污染系统默认 Python。


## 4.8 文件读写：让你的程序能"读数据"

### 4.8.1 读 CSV

```python
import pandas as pd

df = pd.read_csv("data.csv")
print(df.head())
```

### 4.8.2 写 CSV

```python
df.to_csv("output.csv", index=False)
```

### 4.8.3 读 / 写 Excel

```python
# 读
df = pd.read_excel("data.xlsx", sheet_name="Sheet1")

# 写
df.to_excel("output.xlsx", index=False)
```

### 4.8.4 文件路径的小坑

**Mac / Linux 用 `/`，Windows 用 `\`。** 跨平台代码应该用：

```python
import os

path = os.path.join("data", "raw", "2024.csv")
df = pd.read_csv(path)
```

或者用 pathlib：

```python
from pathlib import Path

path = Path("data") / "raw" / "2024.csv"
df = pd.read_csv(path)
```


## 4.9 实战：一个完整的"行情查看脚本"

我们把前面讲的所有内容串起来，写一个 30 行的"行情查看脚本"。

### 4.9.1 完整代码

```python
import akshare as ak

def get_recent_quote(symbol: str, n: int = 5) -> None:
    """获取股票最近 n 个交易日的行情并打印"""
    df = ak.stock_zh_a_hist(
        symbol=symbol,
        period="daily",
        start_date="20240101",
        end_date="20241231",
        adjust="qfq",
    )
    print(f"\n=== {symbol} 最近 {n} 个交易日 ===")
    print(df.tail(n)[["日期", "开盘", "收盘", "最高", "最低", "成交量"]])


def main():
    print("请输入股票代码（如 600036），输入 q 退出：")
    while True:
        symbol = input("> ").strip()
        if symbol.lower() == "q":
            print("Bye!")
            break
        if not symbol:
            continue
        try:
            get_recent_quote(symbol)
        except Exception as e:
            print(f"出错: {e}")


if __name__ == "__main__":
    main()
```

### 4.9.2 跑起来

把代码存为 `quote.py`，终端运行：

```
python quote.py
```

输入 `600036`，会看到招商银行最近 5 个交易日的行情。

**这个脚本用到了这一章讲的：**

- 函数（`get_recent_quote`、`main`）
- 控制流（`while True`、`if`）
- 用户输入（`input`）
- 异常处理（`try / except`）
- 第三方包（`akshare`）
- 模块入口（`if __name__ == "__main__"`）

**30 行代码能做完整的事，这就是 Python。** 等你学完第 6 章数据获取，可以把这里换成"实时"行情；第 16 章加上回测和指标。


## 4.10 本章小结

这一章我们用尽可能短的时间，把 Python 的核心 30% 讲完了。具体来说：

- **环境搭建**：Anaconda / VSCode / Jupyter 三选一，30 分钟搞定
- **变量与数据类型**：数字、字符串、布尔
- **控制流**：if / for / while
- **数据结构**：list / dict / tuple / set，量化里最常用的就是 list 和 dict
- **函数**：把重复动作打包成可复用的小段
- **模块与包**：`import numpy as np`，让代码分文件
- **虚拟环境**：每个项目独立的沙盒
- **文件读写**：CSV / Excel 读和写

**这一章的目的是让你"能动起来"。** 你不需要精通每一个细节，只要能看懂 80% 的代码、自己写 50 行的脚本，就已经够用了。

**下一章我们会把 Python 的能力"放大 10 倍"，NumPy 和 Pandas。** 这两个库是所有量化研究的"工具箱"，学完它们，处理 100 万行的数据和 100 行的数据一样简单。


## 4.11 思考与练习

#### 练习 1：跑通第一个程序

按 4.1 节装好 Python，运行 `print("Hello, 量化")`，把输出截图。

#### 练习 2：写一个"温度转换器"

```python
def c_to_f(celsius):
    return celsius * 9 / 5 + 32

# 测试
print(c_to_f(25))   # 应该输出 77.0
```

扩展：让用户输入摄氏温度，输出华氏温度。

#### 练习 3：写一个"价格报警器"

```python
def check_price(price, lower=10, upper=50):
    if price < lower:
        return "价格过低"
    elif price > upper:
        return "价格过高"
    else:
        return "价格正常"

print(check_price(45))   # 价格过高
print(check_price(20))   # 价格正常
print(check_price(5))    # 价格过低
```

#### 练习 4：写一个"持仓计算器"

```python
positions = {
    "600036": 100,
    "000001": 200,
    "510300": 1000,
}
prices = {
    "600036": 31.0,
    "000001": 12.5,
    "510300": 3.8,
}

# 计算总市值
total = 0
for symbol, qty in positions.items():
    price = prices.get(symbol, 0)
    total += qty * price

print(f"总市值: {total} 元")
```

扩展：把总市值算到分品种、分账户。

#### 练习 5：跑通 4.9 节的脚本

把 4.9 节的代码复制到 `quote.py`，跑起来。**注意：要先 `pip install akshare`**。输入 3 个股票代码（600036、000001、510300），把输出截图。


## 4.12 进一步阅读

- **《笨办法学 Python》**（Zed Shaw），最适合"完全没写过代码"的入门书，一行一行敲过去。
- **《Python 编程：从入门到实践》**（Eric Matthes），经典中的经典，前 8 章够用。
- **Python 官方教程**（[docs.python.org](https://docs.python.org/zh-cn/3/tutorial/)），最权威的"参考"，遇到不会的查这里。
- **Jupyter Notebook 官方文档**，会用 Jupyter 才能高效学习。


## 本章要点速查

- **装环境**：Anaconda 一键搞定，**激活虚拟环境再装包**
- **变量**：数字 / 字符串 / 布尔，**字符串用引号**
- **控制流**：if / for / while，**注意缩进 4 空格**
- **list**：有序数据；**dict**：键值对；**tuple**：不可变；**set**：去重
- **函数**：把重复动作打包，**def + 参数 + return**
- **模块**：每个 `.py` 文件，**`import numpy as np`**
- **虚拟环境**：每个项目独立，**`conda create -n quant python=3.11`**
- **文件读写**：`pd.read_csv` / `df.to_csv`


> 下一章预告：**第 5 章 数据分析基础**，这一章我们要学 NumPy 和 Pandas。这是量化研究的"工具箱"，有了它们，处理 10 万行数据和 10 行数据一样轻松。学完这一章，你就能把第 3 章的"算年化、夏普、最大回撤"用真正高效的代码写出来。
