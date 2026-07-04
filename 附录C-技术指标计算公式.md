# 附录 C 技术指标计算公式

> 这一附录是第 9 章的"工具箱"。所有量化常用技术指标的数学定义都集中在这里，方便你写代码时直接对照。本附录采用统一的记号：$P_t$ 是 $t$ 时刻收盘价，$H_t, L_t$ 是最高最低价，$V_t$ 是成交量。

---

## C.1 均线类

### C.1.1 简单移动平均（MA, SMA）

$$
\text{MA}_t(n) = \frac{1}{n} \sum_{i=t-n+1}^{t} P_i
$$

**Python**：

```python
df["MA5"] = df["close"].rolling(5).mean()
df["MA20"] = df["close"].rolling(20).mean()
```

**TA-Lib**：

```python
import talib
df["MA5"] = talib.MA(df["close"], timeperiod=5)
```

### C.1.2 指数移动平均（EMA）

$$
\begin{cases}
\text{EMA}_t = \alpha P_t + (1 - \alpha) \text{EMA}_{t-1} \\
\alpha = \frac{2}{n + 1}
\end{cases}
$$

$n$ 是窗口长度；$\alpha$ 是平滑系数，越大越敏感。

**初始化**：

$$
\text{EMA}_0 = \frac{1}{n} \sum_{i=0}^{n-1} P_i
$$

### C.1.3 加权移动平均（WMA）

权重线性递增：

$$
\text{WMA}_t(n) = \frac{n P_t + (n-1) P_{t-1} + ... + 1 \cdot P_{t-n+1}}{n + (n-1) + ... + 1}
$$

**TA-Lib**：

```python
df["WMA"] = talib.WMA(df["close"], timeperiod=20)
```

### C.1.4 双指数移动平均（DEMA）

$$
\text{DEMA}_t = 2 \cdot \text{EMA}_t - \text{EMA}(\text{EMA}_t)
$$

```python
df["DEMA"] = talib.DEMA(df["close"], timeperiod=20)
```

### C.1.5 三指数移动平均（TEMA）

$$
\text{TEMA}_t = 3 \cdot \text{EMA}_t - 3 \cdot \text{EMA}(\text{EMA}_t) + \text{EMA}(\text{EMA}(\text{EMA}_t))
$$

```python
df["TEMA"] = talib.TEMA(df["close"], timeperiod=20)
```

### C.1.6 常用参数的"窗口含义"

| 窗口 | 含义 |
|------|------|
| 5 | 1 周 |
| 10 | 2 周 |
| 20 | 1 月 |
| 60 | 3 月 |
| 120 | 半年 |
| 250 | 1 年 |

---

## C.2 MACD

### C.2.1 定义

MACD 由三部分组成：

$$
\begin{cases}
\text{DIF}_t = \text{EMA}_{12}(P_t) - \text{EMA}_{26}(P_t) \\
\text{DEA}_t = \text{EMA}_9(\text{DIF}_t) \\
\text{MACD}_t = 2 \cdot (\text{DIF}_t - \text{DEA}_t) \cdot 100
\end{cases}
$$

### C.2.2 信号

| 状况 | 含义 |
|------|------|
| DIF 上穿 DEA | 金叉，看涨 |
| DIF 下穿 DEA | 死叉，看跌 |
| DIF 在 DEA 上方 | 多头 |
| DIF 在 DEA 下方 | 空头 |
| DIF 与价格背离 | 反转信号 |

**TA-Lib**：

```python
df["DIF"], df["DEA"], df["MACD"] = talib.MACD(
    df["close"],
    fastperiod=12,
    slowperiod=26,
    signalperiod=9
)
```

### C.2.3 实战代码

```python
def macd_signal(df):
    dif, dea, macd = talib.MACD(df["close"], 12, 26, 9)
    signal = np.where(dif > dea, 1, -1)
    return signal
```

---

## C.3 RSI（相对强弱指数）

### C.3.1 定义

$$
\begin{cases}
\text{avg\_gain}_t = \frac{1}{n} \sum \max(\Delta P_i, 0) \quad \text{其中 } i \in [t-n+1, t] \\
\text{avg\_loss}_t = \frac{1}{n} \sum \max(-\Delta P_i, 0) \\
\text{RS}_t = \frac{\text{avg\_gain}_t}{\text{avg\_loss}_t} \\
\text{RSI}_t = 100 - \frac{100}{1 + \text{RS}_t}
\end{cases}
$$

范围 [0, 100]。

### C.3.2 信号

| RSI | 含义 |
|-----|------|
| > 80 | 强烈超买 |
| > 70 | 超买 |
| < 30 | 超卖 |
| < 20 | 强烈超卖 |

**A 股修正**（更严）：

| RSI | 含义（A 股） |
|-----|------|
| > 90 | 强烈超买 |
| > 80 | 超买 |
| < 20 | 超卖 |
| < 10 | 强烈超卖 |

### C.3.3 TA-Lib

```python
df["RSI"] = talib.RSI(df["close"], timeperiod=14)
```

---

## C.4 KDJ（随机指标）

### C.4.1 定义

$$
\begin{cases}
\text{RSV}_t = \frac{P_t - \min_{n}(L)}{\max_{n}(H) - \min_{n}(L)} \times 100 \\
K_t = \frac{2}{3} K_{t-1} + \frac{1}{3} \text{RSV}_t \\
D_t = \frac{2}{3} D_{t-1} + \frac{1}{3} K_t \\
J_t = 3 K_t - 2 D_t
\end{cases}
$$

其中 $\min_{n}(L), \max_{n}(H)$ 是最近 $n$ 天的最低/最高价。

### C.4.2 初始化

$$
K_0 = D_0 = 50
$$

### C.4.3 信号

| J 值 | 含义 |
|------|------|
| J > 100 | 强烈超买 |
| J > 90 | 超买 |
| J < 0 | 超卖 |
| J < 10 | 强烈超卖 |

| 状况 | 含义 |
|------|------|
| K 上穿 D | 金叉，买入 |
| K 下穿 D | 死叉，卖出 |

### C.4.4 TA-Lib 替代

TA-Lib 没有 KDJ，用 STOCH：

```python
df["slowk"], df["slowd"] = talib.STOCH(
    df["high"], df["low"], df["close"],
    fastk_period=9, slowk_period=3, slowd_period=3
)

# J 值可由 K/D 估算：J = 3K - 2D
df["J"] = 3 * df["slowk"] - 2 * df["slowd"]
```

### C.4.5 手写 KDJ

```python
def kdj(df, n=9):
    low_min = df["low"].rolling(n).min()
    high_max = df["high"].rolling(n).max()
    rsv = (df["close"] - low_min) / (high_max - low_min) * 100
    k = rsv.ewm(alpha=1/3, adjust=False).mean()
    d = k.ewm(alpha=1/3, adjust=False).mean()
    j = 3 * k - 2 * d
    return k, d, j
```

---

## C.5 布林带（BOLL）

### C.5.1 定义

$$
\begin{cases}
\text{MID}_t = \text{MA}_t(n) \\
\text{STD}_t = \sqrt{\frac{1}{n-1} \sum_{i=t-n+1}^{t} (P_i - \text{MID}_t)^2} \\
\text{UPPER}_t = \text{MID}_t + k \cdot \text{STD}_t \\
\text{LOWER}_t = \text{MID}_t - k \cdot \text{STD}_t
\end{cases}
$$

默认 $n = 20, k = 2$。

### C.5.2 信号

| 状况 | 含义 |
|------|------|
| 价格突破 UPPER | 超买，可能回调 |
| 价格突破 LOWER | 超卖，可能反弹 |
| 带宽变窄（UPPER - LOWER 缩小） | 即将变盘 |
| 带宽放大 | 趋势加强 |

### C.5.3 TA-Lib

```python
df["upper"], df["middle"], df["lower"] = talib.BBANDS(
    df["close"], timeperiod=20, nbdevup=2, nbdevdn=2
)
```

---

## C.6 ATR（平均真实波幅）

### C.6.1 真实波幅（TR）

$$
\text{TR}_t = \max \left\{ H_t - L_t, \ |H_t - P_{t-1}|, \ |L_t - P_{t-1}| \right\}
$$

### C.6.2 ATR

简单平均：

$$
\text{ATR}_t(n) = \frac{1}{n} \sum_{i=t-n+1}^{t} \text{TR}_i
$$

TA-Lib 默认用 Wilder 平滑：

```
首日：ATR = TR
之后：ATR_t = (n-1)/n * ATR_{t-1} + 1/n * TR_t
```

### C.6.3 应用

- **仓位**：position = risk / ATR
- **止损**：入场价 - k × ATR

### C.6.4 TA-Lib

```python
df["ATR"] = talib.ATR(df["high"], df["low"], df["close"], timeperiod=14)
```

---

## C.7 ADX（平均趋向指数）

### C.7.1 趋向指标（DM）

$$
\begin{cases}
\text{+DM}_t = H_t - H_{t-1} \\
\text{-DM}_t = L_{t-1} - L_t \\
\text{+DM}_t = \max(\text{+DM}_t, 0) \text{ if } \text{+DM}_t > \text{-DM}_t \text{ else } 0 \\
\text{-DM}_t = \max(\text{-DM}_t, 0) \text{ if } \text{-DM}_t > \text{+DM}_t \text{ else } 0
\end{cases}
$$

### C.7.2 真实波幅（TR）

见 C.6.1。

### C.7.3 平滑

$$
\begin{cases}
\text{TR}_t^{\text{smoothed}} = \text{TR}_{t-1}^{\text{smoothed}} - \frac{\text{TR}_{t-1}^{\text{smoothed}}}{n} + \text{TR}_t \\
\text{+DM}_t^{\text{smoothed}} = \text{+DM}_{t-1}^{\text{smoothed}} - \frac{\text{+DM}_{t-1}^{\text{smoothed}}}{n} + \text{+DM}_t \\
\text{-DM}_t^{\text{smoothed}} = \text{-DM}_{t-1}^{\text{smoothed}} - \frac{-\text{DM}_{t-1}^{\text{smoothed}}}{n} + \text{-DM}_t
\end{cases}
$$

### C.7.4 趋向指数（DI）

$$
\begin{cases}
\text{+DI}_t = \frac{\text{+DM}_t^{\text{smoothed}}}{\text{TR}_t^{\text{smoothed}}} \times 100 \\
\text{-DI}_t = \frac{\text{-DM}_t^{\text{smoothed}}}{\text{TR}_t^{\text{smoothed}}} \times 100
\end{cases}
$$

### C.7.5 ADX

$$
\text{ADX}_t = \frac{\text{ADX}_{t-1} \times (n-1) + \text{DX}_t}{n}
$$

其中 $\text{DX} = \frac{|+\text{DI} - \text{-DI}|}{+\text{DI} + \text{-DI}} \times 100$。

### C.7.6 解读

| ADX | 含义 |
|-----|------|
| > 25 | 强趋势 |
| 20-25 | 弱趋势 |
| < 20 | 无趋势（震荡） |

### C.7.7 TA-Lib

```python
df["ADX"] = talib.ADX(df["high"], df["low"], df["close"], timeperiod=14)
df["+DI"] = talib.PLUS_DI(df["high"], df["low"], df["close"], timeperiod=14)
df["-DI"] = talib.MINUS_DI(df["high"], df["low"], df["close"], timeperiod=14)
```

---

## C.8 OBV（能量潮）

### C.8.1 定义

$$
\text{OBV}_t = \begin{cases}
\text{OBV}_{t-1} + V_t & \text{if } P_t > P_{t-1} \\
\text{OBV}_{t-1} - V_t & \text{if } P_t < P_{t-1} \\
\text{OBV}_{t-1} & \text{if } P_t = P_{t-1}
\end{cases}
$$

### C.8.2 信号

- **OBV 上行 + 价格上行**：量价齐升，趋势强
- **OBV 下行 + 价格下行**：空头强
- **OBV 与价格背离**：反转信号

### C.8.3 TA-Lib

```python
df["OBV"] = talib.OBV(df["close"], df["volume"])
```

---

## C.9 CCI（顺势指标）

### C.9.1 定义

$$
\begin{cases}
\text{TP}_t = \frac{H_t + L_t + P_t}{3} \\
\text{MATP}_t = \text{MA}_t(n)(\text{TP}) \\
\text{MD}_t = \frac{1}{n} \sum_{i=t-n+1}^{t} |\text{TP}_i - \text{MATP}_t| \\
\text{CCI}_t = \frac{\text{TP}_t - \text{MATP}_t}{0.015 \cdot \text{MD}_t}
\end{cases}
$$

### C.9.2 信号

| CCI | 含义 |
|-----|------|
| > 100 | 超买 |
| < -100 | 超卖 |

### C.9.3 TA-Lib

```python
df["CCI"] = talib.CCI(df["high"], df["low"], df["close"], timeperiod=14)
```

---

## C.10 Williams %R

### C.10.1 定义

$$
\%R_t = \frac{H_n - P_t}{H_n - L_n} \times 100
$$

其中 $H_n, L_n$ 是过去 $n$ 天的最高/最低价（默认 $n=14$）。

### C.10.2 信号

| %R | 含义 |
|-----|------|
| > -20 | 超买 |
| < -80 | 超卖 |

```python
df["WilliamsR"] = talib.WILLR(df["high"], df["low"], df["close"], timeperiod=14)
```

---

## C.11 抛物线 SAR

### C.11.1 定义

抛物线指标（SAR）逐日更新：

$$
\text{SAR}_t = \text{SAR}_{t-1} + \text{AF} \times (\text{EP} - \text{SAR}_{t-1})
$$

- **AF**：加速因子（默认 0.02，最大 0.2）
- **EP**：极点价（上升趋势是最高价，下降趋势是最低价）

```python
df["SAR"] = talib.SAR(df["high"], df["low"], acceleration=0.02, maximum=0.2)
```

---

## C.12 持仓量（期货专用）

期货专有的"未平仓合约数"（OI）：

```
TA-Lib 没有直接 OI，需要从数据源拿

if OI ↑
   if price ↑  trend 强势
   if price ↓  空头加仓
if OI ↓
   if price ↑  逼空，多头平仓
   if price ↓  恐慌
```

---

## C.13 完整的"指标仪表盘"代码

```python
import talib
import pandas as pd

def indicators_dashboard(df):
    """算所有指标"""
    out = pd.DataFrame(index=df.index)

    # 均线类
    out["MA5"] = talib.MA(df["close"], 5)
    out["MA20"] = talib.MA(df["close"], 20)
    out["MA60"] = talib.MA(df["close"], 60)

    # MACD
    out["DIF"], out["DEA"], out["MACD"] = talib.MACD(
        df["close"], 12, 26, 9
    )

    # RSI
    out["RSI"] = talib.RSI(df["close"], 14)

    # KDJ
    out["slowk"], out["slowd"] = talib.STOCH(
        df["high"], df["low"], df["close"], 9, 3, 3
    )
    out["J"] = 3 * out["slowk"] - 2 * out["slowd"]

    # BOLL
    out["UPPER"], out["MID"], out["LOWER"] = talib.BBANDS(
        df["close"], 20, 2, 2
    )

    # ATR / ADX / OBV
    out["ATR"] = talib.ATR(df["high"], df["low"], df["close"], 14)
    out["ADX"] = talib.ADX(df["high"], df["low"], df["close"], 14)
    out["+DI"] = talib.PLUS_DI(df["high"], df["low"], df["close"], 14)
    out["-DI"] = talib.MINUS_DI(df["high"], df["low"], df["close"], 14)
    out["OBV"] = talib.OBV(df["close"], df["volume"])

    return out
```

---

## C.14 参数推荐表

| 指标 | 短期 | 中期 | 长期 | 备注 |
|------|------|------|------|------|
| MA | 5/10 | 20/30 | 60/120 | 趋势线 |
| MACD | 12/26/9 | — | — | 不变 |
| RSI | 7/9 | 14 | 21/25 | 周期越短越敏感 |
| KDJ | 9/3/3 | — | — | 不变 |
| BOLL | (10, 1.5) | (20, 2) | (60, 2.5) | 周期越长越稳定 |
| ATR | 10 | 14 | 20 | 不影响线型，只影响响应速度 |
| ADX | 10 | 14 | 21 | 周期越短越敏感 |
| KDJ | 9/3/3 | — | — | 不变 |

---

## C.15 常见组合策略

### C.15.1 趋势 + 震荡

```python
def ma_rsi_filter(df):
    """MA 趋势 + RSI 反转"""
    buy = (df["MA5"] > df["MA20"]) & (df["RSI"] < 70)
    sell = (df["MA5"] < df["MA20"]) | (df["RSI"] > 80)
    return np.where(buy, 1, np.where(sell, -1, 0))
```

### C.15.2 双均线 + MACD

```python
def ma_macd_filter(df):
    buy = (df["MA5"] > df["MA20"]) & (df["DIF"] > df["DEA"]) & (df["MACD"] > 0)
    sell = (df["MA5"] < df["MA20"]) & (df["DIF"] < df["DEA"])
    return np.where(buy, 1, np.where(sell, -1, 0))
```

### C.15.3 海龟 + ADX

```python
def turtle_adx(df, donchian=20, adx_th=25):
    upper = df["high"].rolling(donchian).max().shift(1)
    lower = df["low"].rolling(donchian).min().shift(1)
    adx = talib.ADX(df["high"], df["low"], df["close"], 14)

    buy = (df["close"] > upper) & (adx > adx_th)
    sell = (df["close"] < lower) | (adx < adx_th)
    return np.where(buy, 1, np.where(sell, -1, 0))
```

---

## C.16 陷阱与坑

### C.16.1 "金叉就买"的陷阱

- 震荡市频繁金叉死叉
- 必须加 ADX > 25 过滤

### C.16.2 RSI 的"A 股差异"

A 股涨跌停 ±10%（北交所 ±30%），剧烈行情后 RSI 会"卡死"在极端值。**用 A 股调整阈值：30/70 → 20/80。**

### C.16.3 ATR 用过去还是用未来

永远用过去：$\text{ATR}_t$ 用 $t-1$ 的数据算。**用了未来 ATR = 未来函数。**

### C.16.4 布林带"金叉死叉"不存在

布林带没有金叉死叉。金叉死叉是均线和 MACD 的概念。

### C.16.5 ADX 不是动量指标

ADX 只衡量趋势强度，不衡量方向。看 +DI / -DI 判断方向。

### C.16.6 KDJ 在震荡市有信号，趋势市无信号

KDJ 是"逆趋势"指标，强趋势时信号全错。

---

## C.17 速查表（截图保存）

```text
+--------------------------------------------------+
|       技术指标速查（按"看什么"分类）             |
+--------------------------------------------------+
| 趋势                                            |
|   MA/EMA/DEMA/TEMA → 趋势均线                    |
|   MACD → 趋势加速                                |
|   ADX  → 趋势强度                                |
|   SAR  → 趋势跟踪止损                            |
+--------------------------------------------------+
| 震荡                                            |
|   RSI  → 超买超卖                                |
|   KDJ  → 短线反转                                |
|   WilliamsR → 超买超卖                           |
|   CCI  → 极端价                                 |
+--------------------------------------------------+
| 波动                                            |
|   ATR  → 真实波幅                                |
|   BOLL → 通道宽度 + 极端价                       |
+--------------------------------------------------+
| 能量                                            |
|   OBV  → 量价配合                                |
|   OI   → 期货持仓（数据源直接拿）                |
+--------------------------------------------------+
| 中位常用参数                                      |
|   短期线 5/10                                    |
|   中期线 20/60                                   |
|   长期线 120/250                                 |
+--------------------------------------------------+
```

---

## C.18 一句话总结

**技术指标的本质就两类**：一是"看价格方向"（MA、MACD、ADX），二是"看价格偏离"（RSI、KDJ、BOLL）。前者跟随，后者反向。把这两类指标组合使用，比单用任何一类都有效。
