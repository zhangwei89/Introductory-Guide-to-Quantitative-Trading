# 附录 H 国内外常用量化平台与工具

> 这一附录是"工具地图"。做量化需要很多工具：拉数据用什么、写回测用什么、算因子用什么、跑机器学习用什么、对接券商用什么……本附录按"工作流顺序"列出每个环节的主流工具，给出推荐度、适用场景、优缺点。这一节最适合在"决定用什么工具"时翻一下。

---

## H.1 工具全景图

```
[数据源] → [数据存储] → [数据分析] → [回测引擎] → [实盘交易] → [监控运维]
   ↓          ↓           ↓            ↓            ↓           ↓
Tushare    Pandas       TA-Lib      Backtrader    CTP        Streamlit
AKShare    MySQL        Alphalens   Zipline       vn.py      Grafana
Wind       DuckDB       scikit-learn veighna      券商 API    Prometheus
iFinD      Parquet      statsmodels RQAlpha      XTP        supervisor
```

---

## H.2 数据源

### H.2.1 A 股免费数据源

| 工具 | 数据范围 | 实时性 | 推荐度 | 备注 |
|------|----------|--------|--------|------|
| **AKShare** | A 股 / 期货 / 港股 / 美股 | T+1 日线，部分日频 | ★★★★★ | 新手首选，免费中文社区活跃 |
| **Tushare Pro** | A 股 / 期货 / 港股 / 美股 / 基金 | T+1 日线 + 实时（积分） | ★★★★★ | 老牌，积分制 |
| **BaoStock** | A 股日线 / 财务 | T+1 | ★★★ | 简单稳定，不更新但能用 |
| **JQData** | 聚宽数据 | 实时 | ★★★ | 聚宽平台会员免费 |

**A 股免费数据实战代码**：

```python
# AKShare（最常用）
import akshare as ak

# 日 K 线
df = ak.stock_zh_a_hist(symbol="000001", period="daily",
                        start_date="20200101", end_date="20241231",
                        adjust="qfq")

# 沪深 300 成分股
hs300 = ak.index_stock_cons(symbol="000300")

# 财务数据
finance = ak.stock_financial_report_sina(stock="000001", symbol="资产负债表")

# Tushare（更稳定）
import tushare as ts

pro = ts.pro_api("your_token")
df = pro.daily(ts_code="000001.SZ", start_date="20200101", end_date="20241231")
```

### H.2.2 海外数据源

| 工具 | 数据范围 | 推荐度 | 备注 |
|------|----------|--------|------|
| **yfinance** | 美股 / 港股 / 汇率 | ★★★★★ | 最简单 |
| **pandas_datareader** | 多源 | ★★★ | 老牌 |
| **Alpha Vantage** | 美股 / 外汇 | ★★ | 需要 API key |
| **Polygon.io** | 美股实时 + 历史 | ★★★★ | 高质量 |
| **Quandl** | 多类资产 | ★★★ | 部分免费 |
| **CCXT** | 数字资产 | ★★★★ | 加密货币聚合 |

```python
# yfinance
import yfinance as yf
df = yf.download("AAPL", start="2020-01-01", end="2024-12-31")

# CCXT（数字资产）
import ccxt
exchange = ccxt.binance()
ohlcv = exchange.fetch_ohlcv("BTC/USDT", "1d")
```

### H.2.3 商业数据源

| 工具 | 数据范围 | 价格 | 推荐度 |
|------|----------|------|--------|
| **Wind** | 全 A 股 + 港股 + 美股 + 宏观 | 几万 / 年 | ★★★★★ 机构标配 |
| **iFinD（同花顺）** | 全 A 股 + 港股 + 美股 | 几千 / 年 | ★★★★ 性价比 |
| **聚宽 / 米筐数据** | A 股 | 几千 / 年 | ★★★ 与平台绑定 |
| **CSMAR** | 学术数据 | 学校订阅 | ★★★★ 学术研究 |
| **RESSET** | 学术数据 | 几万 / 年 | ★★★ 学术研究 |

### H.2.4 数据源选择建议

| 阶段 | 推荐 |
|------|------|
| 零基础 | AKShare + Tushare（双源对照） |
| 中级 | Tushare Pro + iFinD |
| 高级 / 机构 | Wind + 自行积累 |

---

## H.3 数据存储

### H.3.1 文件格式

| 格式 | 适合 | 优点 | 缺点 |
|------|------|------|------|
| CSV | 小数据、跨工具 | 通用、易读 | 慢、占空间 |
| Parquet | 大数据、列存 | 高压缩、快 | 需要 pd / pyarrow |
| HDF5 | 时序数据 | 快、压缩好 | 仅 Python 生态 |
| Feather | 短时存储 | 极快 | 仅 Python 生态 |
| SQLite | 中等数据 | 单文件、SQL | 并发差 |
| MySQL / Postgres | 大量数据 | 真正数据库 | 需要运维 |

### H.3.2 时序数据库（机构级）

| 工具 | 特点 | 价格 |
|------|------|------|
| InfluxDB | 时序首选 | 开源免费 |
| TimescaleDB | Postgres 扩展 | 开源免费 |
| QuestDB | 高性能 | 开源免费 |
| DolphinDB | 国内首选 | 商业付费 |

### H.3.3 推荐组合

| 阶段 | 存储 |
|------|------|
| 零基础 | CSV + Parquet |
| 中级 | Parquet + SQLite |
| 高级 | MySQL + Parquet |
| 机构 | InfluxDB / DolphinDB |

---

## H.4 数据分析库

### H.4.1 数值与统计

| 库 | 用途 | 推荐度 |
|----|------|--------|
| **NumPy** | 数组、矩阵、计算 | ★★★★★ |
| **Pandas** | 表格、时序数据 | ★★★★★ |
| **SciPy** | 统计、优化、信号 | ★★★★ |
| **statsmodels** | 时间序列、回归 | ★★★★ |
| **scikit-learn** | 机器学习 | ★★★★★ |
| **SymPy** | 符号计算 | ★★ |
| **CuPy** | GPU 加速 NumPy | ★★★★ 大数据用 |

### H.4.2 技术指标

| 库 | 用途 | 推荐度 |
|----|------|--------|
| **TA-Lib** | 全部技术指标 | ★★★★★ 最快最全 |
| **pandas_ta** | 纯 Python 实现 | ★★★★ 安装方便 |
| **ta** | 另一种纯 Python 实现 | ★★★ |
| **finta** | 另一个选择 | ★★★ |

```python
import talib
import pandas_ta as pta

# TA-Lib（C 库，快 10-50 倍）
df["MA20"] = talib.MA(df["close"], 20)
df["RSI"] = talib.RSI(df["close"], 14)

# pandas_ta（纯 Python，易装）
df.ta.sma(length=20, append=True)
df.ta.rsi(length=14, append=True)
```

### H.4.3 因子库

| 库 | 用途 | 推荐度 |
|----|------|--------|
| **Alphalens** | Quantopian 的因子分析 | ★★★★ |
| **jqfactor_analyzer** | 聚宽因子分析 | ★★★ |
| **gplearn** | 遗传规划因子挖掘 | ★★ |

### H.4.4 机器学习 / 深度学习

| 库 | 用途 | 推荐度 |
|----|------|--------|
| **scikit-learn** | 传统 ML | ★★★★★ |
| **XGBoost / LightGBM** | 树模型 | ★★★★★ 量化最爱 |
| **PyTorch** | 深度学习 | ★★★★★ 主流 |
| **TensorFlow** | 深度学习 | ★★★★ 大厂主流 |
| **Keras** | 深度学习高层 API | ★★★ |
| **Stable-Baselines3** | 强化学习 | ★★★ |

---

## H.5 回测框架

### H.5.1 主流回测框架对比

| 框架 | 语言 | 适合 | 推荐度 | 备注 |
|------|------|------|--------|------|
| **Backtrader** | Python | 全场景 | ★★★★★ | 全书主力推荐 |
| **vn.py** | Python | 国内期货 / 股票 | ★★★★★ | 国内最成熟 |
| **Zipline** | Python | 美股 | ★★★ | 停更 |
| **QuantConnect (Lean)** | C# / Python | 多市场 | ★★★★ | 商业平台 |
| **Backtesting.py** | Python | 个人研究 | ★★★★ | 简洁 |
| **vectorbt** | Python | 快速回测 | ★★★★ | 向量化 |
| **bt** | Python | 学术风 | ★★★ | 简洁 |
| **RQAlpha** | Python | 国内股票 | ★★★★ | 米筐维护 |
| **PyAlgoTrade** | Python | 入门 | ★★ | 老旧 |

### H.5.2 Backtrader（全书主力）

**优点**：
- 文档全、社区大
- 内置分析器
- 多数据源、多周期
- 支持实盘对接

**缺点**：
- 性能一般（不要回测 5000 只股票）
- API 复杂（前期学习曲线陡）

**实战安装**：

```bash
pip install backtrader
# 可选：matplotlib（画图）、bokeh（交互画图）
pip install backtrader[plot]
```

### H.5.3 vn.py（国内最成熟）

**优点**：
- 中文社区活跃
- 期货 / 股票 / 数字资产全覆盖
- 内置 CTP、XtQuant 等接口
- 仿真交易（SimNow）可直接用

**缺点**：
- 文档相对分散
- 学习曲线更陡

**安装**：

```bash
pip install vnpy
```

### H.5.4 向量化框架（vectorbt）

**优点**：
- 速度极快（用 NumPy / Numba）
- 适合参数搜索
- API 简洁

```python
import vectorbt as vbt

# 假设已有价格
close = df["close"]
short_ma = vbt.MA.run(close, window=5, short_name="short")
long_ma = vbt.MA.run(close, window=20, short_name="long")

# 信号：金叉买入
entries = short_ma.ma_crossed_above(long_ma)
exits = short_ma.ma_crossed_below(long_ma)

pf = vbt.Portfolio.from_signals(close, entries, exits)
print(pf.stats())
```

### H.5.5 选哪个？

| 阶段 | 推荐 |
|------|------|
| 零基础 | Backtrader（社区 + 全书主力） |
| 中级 / 国内期货 | vn.py |
| 海量参数搜索 | vectorbt |
| 机构多策略 | 自建或 vn.py |

---

## H.6 实盘交易接口

### H.6.1 A 股接口

| 接口 | 提供方 | 支持券商 | 备注 |
|------|--------|----------|------|
| **XTP** | 中泰证券 | 多券商对接 | 国泰君安、华泰、银河等 |
| **CTP** | 上期所 | 期货公司 | 期货专用 |
| **华泰 / 中信 / 招商等 App API** | 各券商 | 单一券商 | 个人可用 |
| **恒生 UFT** | 恒生电子 | 多券商 | 私募级 |
| **华锐 ATMDS** | 华锐 | 中信、国信等 | 私募级 |
| **QMT** | 迅投 | 多券商对接 | 个人可用，门槛 10 万 |
| **PTrade** | 恒生 | 多券商 | 个人可用 |

### H.6.2 期货接口

| 接口 | 特点 |
|------|------|
| **CTP** | 国内期货标准，所有期货公司支持 |
| **飞马（Femas）** | 中信建投等 |
| **易盛（ESunny）** | 多家公司支持 |
| **恒生 UFT** | 金融期货 |

### H.6.3 海外接口

| 接口 | 用途 |
|------|------|
| **Interactive Brokers TWS API** | 全球市场 |
| **Alpaca** | 美股零佣金 |
| **TD Ameritrade** | 美股 |
| **FXCM** | 外汇 |
| **Binance API** | 加密 |
| **Coinbase API** | 加密 |

### H.6.4 选哪个？

| 阶段 | 推荐 |
|------|------|
| 零基础个人 | 先用券商 App 条件单练手 |
| 个人进阶 | 券商 App API + 申请 |
| 个人专业 | QMT / PTrade |
| 机构 | XTP / 恒生 / 华锐 |

---

## H.7 监控与运维

### H.7.1 监控看板

| 工具 | 类型 | 推荐度 |
|------|------|--------|
| **Streamlit** | Python 一键搭 | ★★★★★ 个人首选 |
| **Dash (Plotly)** | Python web 框架 | ★★★★ |
| **Grafana** | 时序数据可视化 | ★★★★★ 业界标准 |
| **Metabase** | 通用 dashboard | ★★★ |

### H.7.2 报警

| 工具 | 用途 |
|------|------|
| **钉钉机器人** | 群消息推送 |
| **企业微信** | 群消息 |
| **Slack Webhook** | 海外 |
| **Twilio** | 短信（付费） |
| **阿里云短信** | 短信（国内付费） |
| **邮件（SMTP）** | 兜底通知 |

### H.7.3 进程守护

| 工具 | 平台 | 推荐度 |
|------|------|--------|
| **supervisor** | Linux | ★★★★★ |
| **systemd** | Linux | ★★★★ 系统自带 |
| **PM2** | Node 跨界 | ★★ |
| **Docker** | 容器化 | ★★★★★ 进阶 |
| **nssm** | Windows | ★★★ |

### H.7.4 日志收集

| 工具 | 推荐度 |
|------|--------|
| **structlog** | ★★★★ Python 结构化日志 |
| **loguru** | ★★★★★ 简单好用的 Python 日志 |
| **ELK (Elasticsearch + Logstash + Kibana)** | ★★★★ 业界标准 |
| **Loki + Grafana** | ★★★★ 轻量级 |

```python
# loguru（一行配置）
from loguru import logger
logger.add("quant.log", rotation="100 MB")
logger.info("策略启动")

# structlog（结构化，更适合机器分析）
import structlog
log = structlog.get_logger()
log.info("order_submitted", symbol="600519", price=1500, qty=100)
```

---

## H.8 在线量化平台（不开本地环境）

### H.8.1 国内在线平台

| 平台 | 适合 | 语言 | 推荐度 | 价格 |
|------|------|------|--------|------|
| **聚宽（JoinQuant）** | A 股 | Python | ★★★★★ | 部分免费 |
| **米筐（RiceQuant）** | A 股 / 期货 | Python | ★★★★ | 部分免费 |
| **优矿（UQER）** | A 股 | Python | ★★★ | 通联数据 |
| **BigQuant** | AI 量化 | Python | ★★★ | 部分免费 |
| **MindGo** | 同花顺 | Python | ★★★ | 免费 |
| **果仁网** | 因子 | 图形化 | ★★ | 免费 |

### H.8.2 海外在线平台

| 平台 | 适合 | 推荐度 |
|------|------|--------|
| **QuantConnect** | 多市场 | ★★★★★ |
| **QuantRocket** | 美股 | ★★★ |
| **Backtest Rookies** | 美股 | ★★ |

### H.8.3 哪个最推荐？

| 目的 | 平台 |
|------|------|
| 零基础练手 | 聚宽（社区 + 教程） |
| A 股多策略 | 聚宽 / 米筐 |
| 美股多市场 | QuantConnect |
| 想自己控制一切 | 本地 Backtrader |

---

## H.9 进阶工具

### H.9.1 IDE 与开发环境

| 工具 | 推荐度 | 适合 |
|------|--------|------|
| **VS Code** | ★★★★★ | 通用首选 |
| **PyCharm Professional** | ★★★★ | 大型项目 |
| **Jupyter Notebook / Lab** | ★★★★★ | 探索、教学 |
| **Spyder** | ★★★ | 学术风 |
| **Cursor** | ★★★★ | AI 辅助（本书第 24 章提到的） |

### H.9.2 版本管理

| 工具 | 推荐度 |
|------|--------|
| **Git** | ★★★★★ |
| **GitHub** | ★★★★★ |
| **GitLab** | ★★★★ 自建 |
| **Gitee** | ★★★ 国内 |

### H.9.3 容器与部署

| 工具 | 推荐度 |
|------|--------|
| **Docker** | ★★★★★ |
| **Docker Compose** | ★★★★ |
| **Kubernetes** | ★★★ 进阶 |
| **阿里云 / 腾讯云** | ★★★★ |
| **AWS** | ★★★★ |

### H.9.4 包管理

```bash
# pip 基础
pip install package-name                 # 安装
pip install -U package-name              # 升级
pip list                                  # 列出已装
pip freeze > requirements.txt           # 导出
pip install -r requirements.txt          # 安装

# conda（Anaconda）
conda install numpy
conda env list
conda create -n quant python=3.10
conda activate quant

# Poetry（进阶）
poetry init
poetry add pandas
poetry install
```

### H.9.5 代码质量

| 工具 | 用途 |
|------|------|
| **Black** | 自动格式化 |
| **flake8** | 代码风格检查 |
| **pylint** | 静态分析 |
| **mypy** | 类型检查 |
| **pytest** | 单元测试 |

---

## H.10 AI 辅助工具

### H.10.1 通用 LLM

| 工具 | 特点 | 推荐度 |
|------|------|--------|
| **ChatGPT (OpenAI)** | 综合最强，编程能力好 | ★★★★★ |
| **Claude (Anthropic)** | 长文本、推理强 | ★★★★★ |
| **Gemini (Google)** | 多模态、搜索好 | ★★★★ |
| **DeepSeek** | 国内免费、中文好 | ★★★★★ 国内首选 |
| **通义千问** | 阿里 | ★★★ |
| **文心一言** | 百度 | ★★★ |

### H.10.2 编程专用 LLM

| 工具 | 特点 |
|------|------|
| **Cursor** | IDE 内置 AI |
| **GitHub Copilot** | 代码补全 |
| **Codeium** | 免费 Copilot 替代 |
| **Cody (Sourcegraph)** | 代码理解 |

### H.10.3 实盘推荐

| 场景 | 工具 |
|------|------|
| 思路脑暴 | Claude / ChatGPT |
| 代码生成 | Cursor / Copilot |
| 信息提取 | Claude（长文本） |
| 国内访问 | DeepSeek / 通义千问 |

---

## H.11 实战"工具栈"推荐

### H.11.1 零基础（入门 0-3 月）

```python
# 数据
akshare + tushare（双源对照）

# 数据分析
pandas + numpy

# 回测
backtrader

# 编程环境
Anaconda + Jupyter Notebook + VS Code
```

### H.11.2 中级（3-12 月）

```python
# 数据
akshare + tushare pro + 自行缓存

# 存储
Parquet + SQLite

# 因子
talib + alphalens

# 回测
backtrader + vectorbt（参数搜索）

# 监控
streamlit

# 部署
阿里云 + supervisor
```

### H.11.3 高级（12 月+）

```python
# 数据
Wind / iFinD + 自建 ETL

# 存储
DolphinDB / InfluxDB

# 因子
talib + 自建因子库 + ML

# 回测
vn.py + 自建引擎

# 实盘
vn.py + QMT / PTrade / XTP

# 监控
Grafana + Prometheus + Loki

# 部署
Docker + Kubernetes
```

### H.11.4 机构级（不展开）

涉及整套 IT 基础设施、合规、运维、安全等。本书到此为止。

---

## H.12 实战选择题："我该选什么？"

### H.12.1 场景 1：刚入门零基础

```
推荐：AKShare + Anaconda + Jupyter + Backtrader
最小安装：pip install backtrader akshare pandas numpy
```

### H.12.2 场景 2：想研究因子

```
推荐：Tushare + Parquet + Pandas + Alphalens
最小安装：pip install tushare pandas alphalens
```

### H.12.3 场景 3：期货高频

```
推荐：vn.py + CTP + 自建系统
最低门槛：50 万 + 期货公司支持
```

### H.12.4 场景 4：机器学习策略

```
推荐：scikit-learn + PyTorch + Backtrader
最小安装：pip install scikit-learn torch backtrader
```

### H.12.5 场景 5：不想自己搞

```
推荐：聚宽 / 米筐 / QuantConnect（在线平台）
```

### H.12.6 场景 6：不想搞硬件

```
推荐：QuantConnect / BigQuant（云端）
```

---

## H.13 一页式速查表

```
+----------------------------------------------------+
|         工具推荐（按场景）                          |
+----------------------------------------------------+
| 零基础        | AKShare + Backtrader + Jupyter     |
| 因子研究      | Tushare + Alphalens + Parquet       |
| 期货交易      | vn.py + CTP                          |
| 实盘监控      | Streamlit + supervisor               |
| AI 辅助       | DeepSeek / Claude / Cursor           |
| 在线练手      | 聚宽 / 米筐 / QuantConnect           |
+----------------------------------------------------+
| 数据规模                                         |
| 100 万行     | CSV                                    |
| 千万行       | Parquet / SQLite                       |
| 亿行         | DuckDB / InfluxDB                       |
+----------------------------------------------------+
| 回测引擎                                         |
| 个人     | Backtrader                              |
| 国内期货 | vn.py                                   |
| 参数搜索 | vectorbt                                |
| 机构     | 自建                                    |
+----------------------------------------------------+
```

---

## H.14 一句话总结

**工具是手段不是目的**：零基础读者用一个 AKShare + Backtrader 就能开始；中级用户需要的也只是多几个库；机构用户才有必要折腾自建系统。最贵的不是工具，是你的时间和注意力——把 70% 时间用在策略本身，才是正路。
