# 第15章 Backtrader 实战

> 本章目标：用 Backtrader 把双均线策略重写一遍。学完本章，你应该能用 Backtrader 处理多品种、多时间框架、多订单类型、回测评价、可视化等工业级功能。


## 15.0 开场：从"自己写循环"到"用框架"

小王自己写的回测程序：

- 50 行核心代码
- 只能跑单品种
- 加新功能要写一堆代码
- 出错了不知道是数据还是逻辑

后来他用了 Backtrader：

- 30 行策略代码 + 10 行配置
- 多品种、多周期
- 自带 Analyzers 算指标
- 出错有 traceback

**框架不是束缚，是杠杆。**

这一章我们用 Backtrader 重写双均线。学完本章，你的回测会从"玩具"升级到"工业级"。


## 15.1 安装 Backtrader

```bash
pip install backtrader
```

**注意：** Backtrader 默认用 pandas DataFrame 喂数据，但需要特定的列名约定。


## 15.2 Backtrader 的核心概念

### 15.2.1 三大组件

| 组件 | 作用 |
|，|，|
| **Cerebro** | 引擎，控制回测流程 |
| **Strategy** | 你的策略逻辑 |
| **Data Feed** | 数据源 |

### 15.2.2 一个最简单的策略

```python
import backtrader as bt

class DualMA(bt.Strategy):
    params = (
        ("short", 5),
        ("long", 20),
    )

    def __init__(self):
        self.ma_short = bt.ind.SMA(period=self.p.short)
        self.ma_long = bt.ind.SMA(period=self.p.long)
        self.crossover = bt.ind.CrossOver(self.ma_short, self.ma_long)

    def next(self):
        if not self.position:
            if self.crossover > 0:
                self.buy()
        elif self.crossover < 0:
            self.sell()
```

**不到 20 行，比第 11 章的 80 行简洁 4 倍。**


## 15.3 数据准备

### 15.3.1 从 AKShare 喂数据

```python
import akshare as ak
import backtrader as bt

df = ak.stock_zh_a_hist(
    symbol="510300", period="daily",
    start_date="20200101", end_date="20241231",
    adjust="qfq"
)
df["日期"] = pd.to_datetime(df["日期"])
df = df.set_index("日期")
df.columns = ["open", "high", "low", "close", "volume", "amount", "amplitude", "pct_change", "change", "turnover"]
df = df[["open", "high", "low", "close", "volume"]]
```

### 15.3.2 转成 Backtrader 数据源

```python
data = bt.feeds.PandasData(
    dataname=df,
    open=0, high=1, low=2, close=3, volume=4,
    openinterest=-1,    # 没有持仓量
)
```


## 15.4 完整回测

### 15.4.1 完整代码

```python
import backtrader as bt
import pandas as pd
import akshare as ak

# ========== 策略定义 ==========
class DualMA(bt.Strategy):
    params = (
        ("short", 5),
        ("long", 20),
        ("stop_loss", 0.05),
    )

    def __init__(self):
        self.ma_short = bt.ind.SMA(period=self.p.short)
        self.ma_long = bt.ind.SMA(period=self.p.long)
        self.crossover = bt.ind.CrossOver(self.ma_short, self.ma_long)
        self.order = None
        self.buy_price = None

    def next(self):
        if self.order:
            return

        if not self.position:
            if self.crossover > 0:
                self.order = self.buy()
        else:
            # 止损
            if self.data.close[0] <= self.buy_price * (1 - self.p.stop_loss):
                self.order = self.sell()
            elif self.crossover < 0:
                self.order = self.sell()

    def notify_order(self, order):
        if order.status == order.Completed:
            if order.isbuy():
                self.buy_price = order.executed.price
        self.order = None


# ========== 数据准备 ==========
df = ak.fund_etf_hist_em(symbol="510300", period="daily",
                          start_date="20200101", end_date="20241231",
                          adjust="qfq")
df["日期"] = pd.to_datetime(df["日期"])
df = df.set_index("日期").sort_index()
df.columns = ["open", "high", "low", "close", "volume", "amount", "amplitude", "pct_change", "change", "turnover"]
df = df[["open", "high", "low", "close", "volume"]]

# ========== Cerebro 配置 ==========
cerebro = bt.Cerebro()
cerebro.addstrategy(DualMA)

data = bt.feeds.PandasData(dataname=df)
cerebro.adddata(data)

cerebro.broker.set_cash(1_000_000)
cerebro.broker.setcommission(commission=0.00015)
cerebro.broker.set_slippage_perc(perc=0.001)

# 加分析器
cerebro.addanalyzer(bt.analyzers.SharpeRatio, _name="sharpe",
                    riskfreerate=0.025, annualize=True)
cerebro.addanalyzer(bt.analyzers.DrawDown, _name="drawdown")
cerebro.addanalyzer(bt.analyzers.Returns, _name="returns")
cerebro.addanalyzer(bt.analyzers.TradeAnalyzer, _name="trades")

# ========== 跑回测 ==========
results = cerebro.run()
strat = results[0]

# 输出指标
print(f"Sharpe: {strat.analyzers.sharpe.get_analysis()['sharperatio']:.2f}")
print(f"最大回撤: {strat.analyzers.drawdown.get_analysis()['max']['drawdown']:.2f}%")
print(f"年化收益: {strat.analyzers.returns.get_analysis()['rnorm100']:.2f}%")

# 画图
cerebro.plot()
```

### 15.4.2 输出示例

```
Sharpe: 0.65
最大回撤: -18.32%
年化收益: 8.45%
```

**30 行配置 + 20 行策略 = 完整的回测。**


## 15.5 多品种回测

```python
symbols = ["510300", "510500", "159915"]
cerebro = bt.Cerebro()
cerebro.addstrategy(DualMA)

for sym in symbols:
    df = ak.fund_etf_hist_em(symbol=sym, period="daily",
                              start_date="20200101", end_date="20241231",
                              adjust="qfq")
    df["日期"] = pd.to_datetime(df["日期"])
    df = df.set_index("日期").sort_index()
    df.columns = ["open", "high", "low", "close", "volume", "amount", "amplitude", "pct_change", "change", "turnover"]
    df = df[["open", "high", "low", "close", "volume"]]

    data = bt.feeds.PandasData(dataname=df, name=sym)
    cerebro.adddata(data)

cerebro.broker.set_cash(1_000_000)
cerebro.run()
```

**策略里通过 `self.datas[0]`、`self.datas[1]` 区分不同品种。**


## 15.6 仓位管理

### 15.6.1 用 Backtrader 的 Sizer

```python
# 方法 1：固定百分比
cerebro.addsizer(bt.sizers.PercentSizer, percents=20)

# 方法 2：固定股数
cerebro.addsizer(bt.sizers.FixedSize, stake=100)

# 方法 3：All-in
cerebro.addsizer(bt.sizers.AllInSizer, percents=95)
```

### 15.6.2 自定义 Sizer（ATR 仓位）

```python
class ATRSizer(bt.Sizer):
    params = (("risk", 0.01),)

    def _getsizing(self, comminfo, cash, data, isbuy):
        if isbuy:
            atr = data.atr[0]    # ATR 指标
            risk_amount = cash * self.p.risk
            size = int(risk_amount / atr / 100) * 100
            return max(size, 100)
        return 0

cerebro.addsizer(ATRSizer, risk=0.01)
```


## 15.7 常用分析器

### 15.7.1 内置分析器

```python
cerebro.addanalyzer(bt.analyzers.SharpeRatio, _name="sharpe")
cerebro.addanalyzer(bt.analyzers.DrawDown, _name="drawdown")
cerebro.addanalyzer(bt.analyzers.Returns, _name="returns")
cerebro.addanalyzer(bt.analyzers.TradeAnalyzer, _name="trades")
cerebro.addanalyzer(bt.analyzers.SQN, _name="sqn")         # 系统质量
cerebro.addanalyzer(bt.analyzers.VWR, _name="vwr")          # 风险调整收益
cerebro.addanalyzer(bt.analyzers.TimeReturn, _name="time_return")  # 时间序列收益
```

### 15.7.2 自定义分析器

```python
class WinRateAnalyzer(bt.Analyzer):
    def __init__(self):
        self.trades = []
        self.current_trade = None

    def notify_trade(self, trade):
        if trade.isclosed:
            self.trades.append(trade.pnl)

    def get_analysis(self):
        wins = [t for t in self.trades if t > 0]
        return {
            "总交易次数": len(self.trades),
            "胜率": len(wins) / len(self.trades) if self.trades else 0,
            "平均盈利": sum(wins) / len(wins) if wins else 0,
            "平均亏损": sum([t for t in self.trades if t < 0]) / max(1, len(self.trades) - len(wins)),
        }

cerebro.addanalyzer(WinRateAnalyzer, _name="winrate")
```


## 15.8 优化参数

```python
cerebro.optstrategy(DualMA, short=range(3, 10), long=range(15, 30, 5))

results = cerebro.run()

# 看最优参数
for result in results:
    p = result[0].params
    sharpe = result[0].analyzers.sharpe.get_analysis()["sharperatio"]
    print(f"short={p.short}, long={p.long}, sharpe={sharpe:.2f}")
```

**注意：优化参数要谨慎，容易过拟合。第 14 章讲过。**


## 15.9 本章小结

这一章我们用 Backtrader 重写了双均线策略：

- **30 行策略代码 + 10 行配置** vs 第 11 章的 80 行手写代码
- **多品种、多周期、多订单类型**
- **自带分析器**：夏普、回撤、收益、交易统计
- **可视化**：净值曲线、回撤、信号点

**学完本章，你应该能：**

- 用 Backtrader 跑任意策略
- 加自定义分析器算胜率、盈亏比
- 多品种、多周期并行回测
- 用 Sizer 控制仓位

**下一章我们讲回测评价，第 16 章。会讲如何深度评估一个回测结果，识别过拟合，看真实可信度。**


## 15.10 思考与练习

#### 练习 1：跑双均线

把 15.4.1 的代码复制下来，跑一次沪深 300ETF 的回测。

#### 练习 2：加自定义分析器

写一个分析器，计算最大连胜 / 连败次数。

#### 练习 3：多品种回测

把策略改成同时交易 3 只 ETF，看资金曲线。

#### 练习 4：参数优化

用 `optstrategy` 找最优 (short, long) 组合，画出热力图。

#### 练习 5：加 ATR Sizer

把 15.6.2 的 ATRSizer 加到双均线策略，看最大回撤是否改善。


## 15.11 进一步阅读

- **Backtrader 官方文档**（[backtrader.com](https://www.backtrader.com/docu/)）， 函数大全。
- **Backtrader GitHub 示例**， 各种策略实现。
- **《Python 量化交易实战》** ， 中文 Backtrader 教程。


## 本章要点速查

- **3 大组件**：Cerebro + Strategy + Data Feed
- **策略写法**：`__init__` + `next` + `notify_order`
- **数据格式**：DataFrame 6 列（OHLCV）
- **分析器**：夏普、回撤、收益、交易统计
- **Sizer**：固定 / 百分比 / 自定义 ATR
- **参数优化**：`optstrategy`，**谨慎过拟合**


> 下一章预告：**第 16 章 回测评价**，这一章我们讲如何深度评估一个回测结果。会讲年化的"水分"、过拟合的识别、Walk-Forward 检验、真实可信度。
