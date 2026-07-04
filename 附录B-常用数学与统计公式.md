# 附录 B 常用数学与统计公式

> 这一附录是"公式字典"。第 3 章讲收益与风险的时候说过：评价一条收益曲线不是看斜率，是看形状。本附录把这些"形状指标"的数学定义完整列出来，方便你写代码时查询。

---

## B.1 收益类指标

### B.1.1 简单收益率

**单期简单收益率**：

$$
r_t = \frac{P_t - P_{t-1}}{P_{t-1}} = \frac{P_t}{P_{t-1}} - 1
$$

**对数收益率**（连续复利）：

$$
r_t^{\log} = \ln \left( \frac{P_t}{P_{t-1}} \right) = \ln P_t - \ln P_{t-1}
$$

**为什么用对数？** 因为 $\ln(P_t / P_{t-1}) + \ln(P_{t-1} / P_{t-2}) = \ln(P_t / P_{t-2})$，可加性更好。简单收益率是"乘法"，对数收益率是"加法"。

**两种收益率的关系**：

$$
r^{\log} \approx r - \frac{r^2}{2} \quad (\text{小收益时近似相等})
$$

### B.1.2 累计收益率

$$
R_{\text{cum}} = \prod_{t=1}^{n} (1 + r_t) - 1 = \frac{P_n - P_0}{P_0}
$$

### B.1.3 年化收益率（几何）

$$
R_{\text{annual}} = \left( \prod_{t=1}^{n} (1 + r_t) \right)^{P / n} - 1
$$

其中 $P$ 是年化期数（A 股 = 252，期货 = 250-2500，分钟线 = $252 \times 240$ 等）。

### B.1.4 年化收益率（算术）

$$
\bar{r}_{\text{annual}} = \bar{r} \times P
$$

**注意：算术年化永远 ≥ 几何年化**（差的量是二阶方差）：

$$
\bar{r}_{\text{arith}} = (1 + R_{\text{geom}})^{1/n} - 1 + \frac{\sigma^2}{2P}
$$

### B.1.5 多期几何平均

$$
R_{\text{geom}} = \left( \prod_{t=1}^{n}(1 + r_t) \right)^{1/n} - 1
$$

### B.1.6 收益序列的 Python 实现

```python
import numpy as np

def simple_return(prices):
    """简单收益率"""
    return prices.pct_change().dropna()

def log_return(prices):
    """对数收益率"""
    return np.log(prices / prices.shift(1)).dropna()

def annualized_return(returns, periods_per_year=252):
    """年化收益率（几何）"""
    cum = (1 + returns).prod()
    n_periods = len(returns)
    years = n_periods / periods_per_year
    return cum ** (1 / years) - 1
```

---

## B.2 风险类指标

### B.2.1 方差与标准差

**总体方差**：

$$
\sigma^2 = \frac{1}{N} \sum_{t=1}^{N} (r_t - \bar{r})^2
$$

**样本方差**（无偏估计，分母 N-1）：

$$
s^2 = \frac{1}{N-1} \sum_{t=1}^{N} (r_t - \bar{r})^2
$$

**样本标准差**：

$$
s = \sqrt{s^2} = \sqrt{\frac{1}{N-1} \sum_{t=1}^{N} (r_t - \bar{r})^2}
$$

### B.2.2 年化波动率

$$
\sigma_{\text{annual}} = \sigma_{\text{daily}} \times \sqrt{P}
$$

不同频率对应的 $P$：

| 数据频率 | $P$（每年期数） |
|---------|-----------------|
| 日线（A 股） | 252 |
| 日线（期货） | 250 |
| 周线 | 52 |
| 月线 | 12 |
| 小时线（A 股 4 小时） | 1008 |
| 5 分钟线 | 60480 |

### B.2.3 下行波动率（仅看亏损日）

$$
\sigma_{\text{down}} = \sqrt{\frac{1}{N-1} \sum_{r_t < \tau} (r_t - \tau)^2}
$$

其中 $\tau$ 是阈值（通常取 0 或无风险收益率）。

### B.2.4 最大回撤（Max Drawdown, MDD）

定义：从历史最高点跌到之后某点的最大跌幅。

$$
\text{MDD} = \max_{t} \frac{P_t - P_{\text{peak}, t}}{P_{\text{peak}, t}}
$$

其中 $P_{\text{peak}, t} = \max_{s \leq t} P_s$。

**Python 实现**：

```python
def max_drawdown(equity):
    """最大回撤（返回负数）"""
    cummax = equity.cummax()
    drawdown = (equity - cummax) / cummax
    return drawdown.min()
```

### B.2.5 回撤持续时间（Drawdown Duration）

$$
T_{\text{DD}} = t_{\text{recovery}} - t_{\text{peak}}
$$

最长回撤时间：所有回撤持续时间的最大值。

### B.2.6 VaR（Value at Risk，风险价值）

**历史 VaR**：

$$
\text{VaR}_{\alpha} = -\text{Quantile}_{1-\alpha}(r_t)
$$

例如 $\alpha = 0.05$ 表示"5% 的概率亏损超过 VaR"。

**参数化 VaR**（假设正态分布）：

$$
\text{VaR}_{\alpha} = -(\mu + z_{1-\alpha} \cdot \sigma)
$$

其中 $z_{1-\alpha}$ 是正态分布分位数（$\alpha=0.05$ 时 $z=1.645$）。

### B.2.7 CVaR（Conditional VaR / Expected Shortfall）

$$
\text{CVaR}_{\alpha} = -E[r_t \mid r_t \leq -\text{VaR}_{\alpha}]
$$

**含义：** 当亏损超过 VaR 时的"平均亏损"。

---

## B.3 综合指标

### B.3.1 夏普比率（Sharpe Ratio）

$$
\text{Sharpe} = \frac{\bar{r}_p - r_f}{\sigma_p}
$$

其中：
- $\bar{r}_p$：策略平均收益（年化）
- $r_f$：无风险收益率（年化）
- $\sigma_p$：策略波动率（年化）

**判定**：

| Sharpe | 评价 |
|--------|------|
| < 0 | 不如无风险 |
| 0.5 | 及格 |
| 1.0 | 良好 |
| 2.0 | 优秀 |
| > 3.0 | 异常（怀疑过拟合） |

**Python 实现**：

```python
def sharpe(returns, rf=0.025, periods=252):
    excess = returns - rf / periods
    return excess.mean() / excess.std() * np.sqrt(periods)
```

### B.3.2 索提诺比率（Sortino Ratio）

只看下行波动率：

$$
\text{Sortino} = \frac{\bar{r}_p - r_f}{\sigma_{\text{down}}}
$$

**适用：** 比夏普更"温柔"，不惩罚赚钱时的大波动。

### B.3.3 卡玛比率（Calmar Ratio）

$$
\text{Calmar} = \frac{R_{\text{annual}}}{|\text{MDD}|}
$$

**适用：** 关心最大回撤的投资者常用。

### B.3.4 信息比率（Information Ratio, IR）

$$
\text{IR} = \frac{\bar{r}_p - \bar{r}_b}{\text{TE}}
$$

其中：
- $\bar{r}_p$：策略收益
- $\bar{r}_b$：基准收益
- $\text{TE}$：跟踪误差（TE = $\text{std}(r_p - r_b)$）

**适用：** 相对基准的超额收益稳定性。

### B.3.5 Omega 比率

$$
\Omega(\tau) = \frac{\int_\tau^{+\infty} (1 - F(x)) dx}{\int_{-\infty}^{\tau} F(x) dx}
$$

**直觉：** "赚的幅度 / 亏的幅度"，$\tau$ 是阈值。

### B.3.6 综合指标 Python 实现

```python
def calc_all_metrics(returns, rf=0.025, periods=252):
    """算所有指标"""
    annual = (1 + returns).prod() ** (periods / len(returns)) - 1
    vol = returns.std() * np.sqrt(periods)

    excess = returns - rf / periods
    sharpe = excess.mean() / excess.std() * np.sqrt(periods)

    downside = returns[returns < 0].std() * np.sqrt(periods)
    sortino = excess.mean() / downside * np.sqrt(periods) if downside > 0 else np.nan

    equity = (1 + returns).cumprod()
    cummax = equity.cummax()
    mdd = ((equity - cummax) / cummax).min()

    calmar = annual / abs(mdd) if mdd < 0 else np.nan

    return {
        "年化收益": f"{annual:.2%}",
        "波动率": f"{vol:.2%}",
        "夏普": round(sharpe, 2),
        "索提诺": round(sortino, 2),
        "最大回撤": f"{mdd:.2%}",
        "卡玛": round(calmar, 2),
    }
```

---

## B.4 胜率与盈亏比

### B.4.1 胜率

$$
\text{胜率} = \frac{N_{\text{win}}}{N_{\text{total}}}
$$

### B.4.2 盈亏比

$$
\text{盈亏比} = \frac{\overline{P_{\text{win}}}}{\overline{|P_{\text{loss}}|}}
$$

### B.4.3 单笔期望收益

$$
E[r] = \text{胜率} \times \overline{P_{\text{win}}} - (1 - \text{胜率}) \times \overline{|P_{\text{loss}}|}
$$

只有 $E[r] > 0$ 策略长期才赚钱。

### B.4.4 凯利公式

$$
f^* = \frac{p}{a} - \frac{q}{b}
$$

其中：
- $p$：胜率
- $q = 1 - p$：败率
- $a = \overline{|P_{\text{loss}}|}$：平均亏损
- $b = \overline{P_{\text{win}}}$：平均盈利

**简化版**：

$$
f^* = p - \frac{q}{\text{盈亏比}}
$$

### B.4.5 实战代码

```python
def kelly(win_rate, win_loss_ratio):
    """凯利最优仓位"""
    return win_rate - (1 - win_rate) / win_loss_ratio

# 例：胜率 60%，盈亏比 1.5
# f* = 0.6 - 0.4 / 1.5 = 0.333，理论下注 33%
# 实战用半凯利 16%
```

---

## B.5 统计检验

### B.5.1 t 检验（均值是否显著 ≠ 0）

**单样本 t 统计量**：

$$
t = \frac{\bar{x} - \mu_0}{s / \sqrt{n}}
$$

其中 $\mu_0$ 是被检验的均值（如 0），$s$ 是样本标准差。

**Python**：

```python
from scipy import stats
t_stat, p_value = stats.ttest_1samp(returns, 0)
print(f"t = {t_stat:.2f}, p = {p_value:.3f}")
# p < 0.05 拒绝"收益均值为 0"的假设
```

### B.5.2 正态性检验

**Shapiro-Wilk 检验**（小样本）：

```python
from scipy import stats
stat, p = stats.shapiro(returns)
print(f"Shapiro p = {p:.3f}")           # p < 0.05 → 非正态
```

**Jarque-Bera 检验**（大样本）：

$$
JB = \frac{n}{6} \left( S^2 + \frac{(K-3)^2}{4} \right)
$$

其中 $S$ 是偏度（skewness），$K$ 是峰度（kurtosis）。

```python
from scipy import stats
stat, p = stats.jarque_bera(returns)
```

**经验法则**：金融收益序列几乎都不是正态分布的（尖峰厚尾）。

### B.5.3 相关性检验

**Pearson 相关系数**：

$$
\rho_{xy} = \frac{\text{Cov}(x, y)}{\sigma_x \sigma_y} = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum (x_i - \bar{x})^2 \sum (y_i - \bar{y})^2}}
$$

范围 $[-1, 1]$。

**Spearman 秩相关系数**（对异常值更稳健）：

```python
from scipy import stats
rho, p = stats.spearmanr(returns_a, returns_b)
```

### B.5.4 单位根检验（ADF，策略常用）

**检验时间序列是否平稳**：

```python
from statsmodels.tsa.stattools import adfuller
stat, p, *_ = adfuller(returns)
print(f"ADF stat = {stat:.2f}, p = {p:.3f}")
# p < 0.05 → 平稳（不能拒绝平稳假设的实际解读：拒绝"非平稳"）
```

**注意：** 实际中 ADF 是检验 H0: 存在单位根（非平稳）。p < 0.05 时拒绝 H0，说明序列平稳。

### B.5.5 自相关检验（Ljung-Box）

**检验序列是否有自相关**：

```python
from statsmodels.stats.diagnostic import acorr_ljungbox
result = acorr_ljungbox(returns, lags=10)
print(result)                          # 看 p 值
```

p < 0.05 → 序列有显著自相关，**可能可以用序列模型预测**。

---

## B.6 因子模型

### B.6.1 CAPM（单因子模型）

$$
r_i - r_f = \alpha_i + \beta_i (r_m - r_f) + \epsilon_i
$$

- $\alpha_i$：超额收益
- $\beta_i$：对市场的敏感度
- $r_m - r_f$：市场风险溢价

### B.6.2 Fama-French 三因子

$$
r_i - r_f = \alpha_i + \beta_1 (r_m - r_f) + \beta_2 \cdot \text{SMB} + \beta_3 \cdot \text{HML} + \epsilon_i
$$

- **SMB**（Small Minus Big）：小盘股减大盘股
- **HML**（High Minus Low）：高账面市值比减低账面市值比

### B.6.3 Fama-French 五因子

在三因子上加：

$$
... + \beta_4 \cdot \text{RMW} + \beta_5 \cdot \text{CMA}
$$

- **RMW**（Robust Minus Weak）：高利润减低利润
- **CMA**（Conservative Minus Aggressive）：低投资减高投资

### B.6.4 因子检验：IC 与 ICIR

**IC（Information Coefficient，信息系数）**：

$$
\text{IC}_t = \text{Corr}(F_t, R_{t+1})
$$

$F_t$ 是 $t$ 时刻的因子值，$R_{t+1}$ 是 $t+1$ 的收益。

**ICIR（信息比率）**：

$$
\text{ICIR} = \frac{\bar{\text{IC}}}{\sigma(\text{IC})}
$$

**判定**：

| ICIR | 评价 |
|------|------|
| < 0.5 | 弱 |
| 0.5-1.0 | 一般 |
| 1.0-2.0 | 强 |
| > 2.0 | 异常（怀疑过拟合） |

### B.6.5 因子 Python 实现

```python
import pandas as pd
import numpy as np

def calc_ic(factor, next_returns):
    """IC：因子与下期收益的秩相关系数"""
    df = pd.DataFrame({"factor": factor, "ret": next_returns}).dropna()
    return df["factor"].corr(df["ret"])

def calc_icir(factor, next_returns):
    """ICIR：IC 序列的均值 / 标准差"""
    # 按时间分组算截面 IC
    dates = factor.index.get_level_values(0).unique()
    ics = []
    for date in dates[:-1]:
        f_t = factor.loc[date]
        r_next = next_returns.loc[date]
        merged = pd.DataFrame({"f": f_t, "r": r_next}).dropna()
        if len(merged) > 5:
            ics.append(merged["f"].corr(merged["r"]))
    ic_series = pd.Series(ics)
    return ic_series.mean() / ic_series.std()
```

---

## B.7 投资组合

### B.7.1 两资产组合

$$
r_p = w_1 r_1 + w_2 r_2
$$

$$
\sigma_p^2 = w_1^2 \sigma_1^2 + w_2^2 \sigma_2^2 + 2 w_1 w_2 \rho_{12} \sigma_1 \sigma_2
$$

### B.7.2 N 资产组合（矩阵形式）

$$
\sigma_p^2 = w^\top \Sigma w
$$

其中 $w$ 是权重向量，$\Sigma$ 是协方差矩阵。

### B.7.3 等权重组合

$$
w_i = \frac{1}{N}, \quad i = 1, ..., N
$$

### B.7.4 风险平价（Risk Parity）

每个资产贡献相等的风险：

$$
\frac{\partial \sigma_p}{\partial w_i} \cdot w_i = \text{const}, \quad \forall i
$$

**近似解**：

$$
w_i \propto \frac{1}{\sigma_i}
$$

```python
def risk_parity_weights(returns):
    """近似风险平价"""
    vols = returns.std()
    inv_vol = 1 / vols
    return inv_vol / inv_vol.sum()
```

### B.7.5 最大夏普组合

求解：

$$
\max_w \frac{r_p - r_f}{\sigma_p} = \max_w \frac{w^\top \mu - r_f}{\sqrt{w^\top \Sigma w}}
$$

```python
from scipy.optimize import minimize

def neg_sharpe(w, mu, cov, rf=0.025):
    """负夏普（用于最小化）"""
    r_p = w @ mu
    vol_p = np.sqrt(w @ cov @ w)
    return -(r_p - rf) / vol_p

def max_sharpe_weights(mu, cov, rf=0.025):
    """最大夏普权重"""
    n = len(mu)
    cons = ({"type": "eq", "fun": lambda w: w.sum() - 1},)
    bounds = [(0, 1)] * n
    result = minimize(neg_sharpe, x0=np.ones(n)/n,
                      args=(mu, cov, rf),
                      bounds=bounds, constraints=cons)
    return result.x
```

---

## B.8 时间序列

### B.8.1 自相关（ACF）

$$
\text{ACF}(k) = \frac{\sum_{t=k+1}^{N} (r_t - \bar{r})(r_{t-k} - \bar{r})}{\sum_{t=1}^{N} (r_t - \bar{r})^2}
$$

### B.8.2 偏自相关（PACF）

在控制了中间 lag 后的相关性。

### B.8.3 AR(p) 模型

$$
r_t = c + \phi_1 r_{t-1} + \phi_2 r_{t-2} + ... + \phi_p r_{t-p} + \epsilon_t
$$

### B.8.4 MA(q) 模型

$$
r_t = \mu + \epsilon_t + \theta_1 \epsilon_{t-1} + ... + \theta_q \epsilon_{t-q}
$$

### B.8.5 ARMA(p, q)

AR 和 MA 的组合。

### B.8.6 GARCH(1, 1) - 波动率建模

$$
\sigma_t^2 = \omega + \alpha \epsilon_{t-1}^2 + \beta \sigma_{t-1}^2
$$

常用拟合：

```python
from arch import arch_model
model = arch_model(returns * 100, vol="GARCH", p=1, q=1)
result = model.fit()
print(result.summary())
```

---

## B.9 概率分布

### B.9.1 正态分布

$$
f(x) = \frac{1}{\sigma \sqrt{2\pi}} \exp \left( -\frac{(x - \mu)^2}{2\sigma^2} \right)
$$

### B.9.2 学生 t 分布（更拟合金融尖峰厚尾）

$$
f(x) = \frac{\Gamma((v+1)/2)}{\sqrt{v\pi} \Gamma(v/2)} \left( 1 + \frac{x^2}{v} \right)^{-(v+1)/2}
$$

$\nu$ 为自由度，$\nu < 30$ 时尾部更厚。

### B.9.3 偏态 t 分布

```python
from scipy.stats import skewnorm
# skewnorm.pdf(x, a, loc, scale)，a 是偏态参数
```

### B.9.4 实战建议

金融收益序列通常：
- 偏度 < 0（左偏）
- 峰度 > 3（厚尾）
- 自相关接近 0
- 波动率聚类（ARCH 效应）

### B.9.5 分位数

```python
import numpy as np

q = np.percentile(returns, [5, 25, 50, 75, 95])
print(q)
# 5% 分位 = "95% 置信的最坏情况"
```

---

## B.10 平滑与滤波

### B.10.1 简单移动平均（MA）

$$
\text{MA}_t(n) = \frac{1}{n} \sum_{i=t-n+1}^{t} P_i
$$

### B.10.2 指数移动平均（EMA）

$$
\text{EMA}_t = \alpha P_t + (1 - \alpha) \text{EMA}_{t-1}
$$

其中 $\alpha = \frac{2}{n+1}$，$n$ 是"窗口长度"。

**MA vs EMA**：EMA 更敏感（对近期价格加权更高）。

### B.10.3 双指数移动平均（DEMA）

$$
\text{DEMA}_t = 2 \times \text{EMA}_t - \text{EMA}(\text{EMA}_t)
$$

### B.10.4 三指数移动平均（TEMA）

$$
\text{TEMA}_t = 3 \times \text{EMA}_t - 3 \times \text{EMA}(\text{EMA}_t) + \text{EMA}(\text{EMA}(\text{EMA}_t))
$$

### B.10.5 Kalman 滤波

**状态空间模型**：

$$
\begin{cases}
x_t = A x_{t-1} + w_t & (\text{状态方程})\\
y_t = H x_t + v_t & (\text{观测方程})
\end{cases}
$$

金融应用：动态线性回归、自适应均线。

```python
from filterpy.kalman import KalmanFilter
kf = KalmanFilter(dim_x=1, dim_z=1)
kf.x = np.array([0.])                # 初始状态
kf.F = np.array([[1.]])               # 状态转移
kf.H = np.array([[1.]])               # 观测矩阵
kf.P *= 1000                          # 初始协方差
kf.R = 5                              # 观测噪声
kf.Q = 0.1                            # 过程噪声

for z in prices:
    kf.predict()
    kf.update(z)
```

---

## B.11 优化算法

### B.11.1 梯度下降

$$
\theta_{t+1} = \theta_t - \eta \nabla J(\theta_t)
$$

$\eta$ 是学习率。

### B.11.2 牛顿法

$$
\theta_{t+1} = \theta_t - H^{-1}(\theta_t) \nabla J(\theta_t)
$$

$H$ 是 Hessian 矩阵。

### B.11.3 随机梯度下降（SGD）

$$
\theta_{t+1} = \theta_t - \eta \nabla J(\theta_t; x_i, y_i)
$$

每次用一个样本。

### B.11.4 Adam 优化器

动量 + 自适应学习率。

```python
import torch
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
```

### B.11.5 量化里的优化场景

| 场景 | 方法 |
|------|------|
| 找最优参数 | 网格搜索、贝叶斯优化 |
| 算组合权重 | scipy.optimize.minimize |
| 训练神经网络 | Adam / SGD / LBFGS |
| 组合优化 | 凸优化、QP |

---

## B.12 速查表（截图保存）

```text
+------------------------------------------------------+
|        量化最常用的 10 个公式                         |
+------------------------------------------------------+
| 简单收益率  r = P_t/P_{t-1} - 1                       |
| 对数收益率  r = ln(P_t / P_{t-1})                     |
| 年化波动率  σ_a = σ_d × √P                            |
| 夏普比率   Sharpe = (r - r_f) / σ                    |
| 最大回撤   MDD = max((P_t - Peak_t) / Peak_t)         |
| 胜率      WR = 赢的次数 / 总次数                       |
| 盈亏比    PL = 平均盈利 / 平均亏损                     |
| 凯利公式   f* = p - q / b                             |
| IC       Corr(F_t, R_{t+1})                          |
| 风险平价   w_i ∝ 1/σ_i                                |
+------------------------------------------------------+
| 实战阈值（粗略）                                       |
| Sharpe 优秀 ≥ 1.0                                     |
| Calmar  优秀 ≥ 1.0                                    |
| Sortino 优秀 ≥ 1.5                                    |
| 最大回撤 控制 < 20%                                    |
| 胜率     30-70% 都合理                                |
| 盈亏比    ≥ 1.5                                       |
| 换手率    < 500%/年                                   |
+------------------------------------------------------+
```

---

## B.13 一句话总结

**量化的数学本质就三件事**：用统计描述收益分布、用矩阵描述资产关系、用优化找到最优权重。剩下的一切——高级指标、风险模型、组合优化 — 都只是这三件事的精细化。
