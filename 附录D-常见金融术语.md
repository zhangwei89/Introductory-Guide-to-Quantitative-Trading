# 附录 D 常见金融术语

> 这一附录是"金融术语词典"。做量化的人经常被一堆术语搞混：T+1 是什么？印花税怎么算？IC 是什么的缩写？这一附录按"主题分类"，覆盖做量化必须知道的全部常用词。建议零基础读者先通读一遍，建立框架；之后用到哪个查哪个。

---

## D.1 股票基础术语

| 术语 | 全称 | 含义 |
|------|------|------|
| A 股 | A Share | 在中国境内上市、用人民币交易的普通股票 |
| B 股 | B Share | 以外币计价的人民币特种股票 |
| H 股 | H Share | 在香港上市的内地企业股票 |
| 美股 | US Stock | 在美国市场交易的股票 |
| 港股 | HK Stock | 在香港联交所交易的股票 |
| 主板 | Main Board | 上交所、深交所主板（000xxx, 600xxx, 601xxx, 603xxx） |
| 创业板 | ChiNext | 深交所创业板（300xxx） |
| 科创板 | STAR Market | 上交所科创板（688xxx） |
| 北交所 | BSE | 北京证券交易所 |
| ST 股 | Special Treatment | 财务异常股票，涨跌幅 ±5% |
| *ST 股 | — | 退市预警股，涨跌幅 ±5% |
| 蓝筹股 | Blue Chip | 大盘、业绩稳定、有代表性的股票 |
| 成长股 | Growth Stock | 业绩高速增长的股票（vs 价值股） |
| 价值股 | Value Stock | 估值低、业绩稳定的股票（vs 成长股） |
| 题材股 | Theme Stock | 因某个"概念 / 热点"被资金关注的股票 |

---

## D.2 股票交易规则（A 股）

| 术语 | 全称 | 含义 |
|------|------|------|
| T+1 | T+1 Settlement | 今天买的股票，明天才能卖（A 股规则） |
| T+0 | T+0 Settlement | 当天买的当天能卖（美股、港股、期货） |
| 涨跌停 | Price Limit | 个股当日涨跌幅限制（A 股 ±10%，ST ±5%） |
| 集合竞价 | Call Auction | 9:15-9:25 集中撮合 |
| 连续竞价 | Continuous Auction | 9:30-11:30、13:00-15:00 连续撮合 |
| 停牌 | Suspension | 因重要事项暂停交易 |
| 复牌 | Resumption | 停牌后恢复交易 |
| 除权 | Ex-Right | 送股除权，价格调整为"扣股权" |
| 除息 | Ex-Dividend | 分红除息，价格调整为"扣股息" |
| 复权 | Adjustment | 把历史价格调整到"含权 / 含息"或"不含" |
| 前复权（qfq） | Forward Adjustment | 以最新价为基准，反向调整历史 |
| 后复权（hfq） | Backward Adjustment | 以历史价为基准，最新价不变 |
| 龙虎榜 | Longhubang | 涨跌幅超 7%、换手率超 20% 等异常交易公开榜单 |
| 融资融券 | Margin Trading | 借钱买股票（融资）/借股票卖（融券） |
| 北向资金 | Northbound Flow | 港资通过沪深港通买入 A 股的资金 |
| 南向资金 | Southbound Flow | 内资通过沪深港通买入港股的资金 |
| 沪股通 | Shanghai-HK Stock Connect | 港资买 A 股沪市 |
| 深股通 | Shenzhen-HK Stock Connect | 港资买 A 股深市 |

---

## D.3 估值术语

| 术语 | 全称 | 公式 | 含义 |
|------|------|------|------|
| PE / PE-TTM | Price to Earnings | $P / E$ | 市盈率，越小越便宜 |
| PB | Price to Book | $P / B$ | 市净率，越小越便宜 |
| PS | Price to Sales | $P / S$ | 市销率 |
| PCF | Price to Cash Flow | $P / CF$ | 市现率 |
| PEG | PE / Growth | $PE / g$ | PE 同比增速比 |
| EV / EBITDA | Enterprise Value / EBITDA | — | 企业价值倍数 |
| EPS | Earnings per Share | 净利润 / 总股本 | 每股收益 |
| BVPS | Book Value per Share | 净资产 / 总股本 | 每股净资产 |
| ROE | Return on Equity | 净利润 / 净资产 | 净资产收益率 |
| ROA | Return on Assets | 净利润 / 总资产 | 总资产收益率 |
| ROIC | Return on Invested Capital | — | 投入资本回报率 |
| 股息率 | Dividend Yield | 分红 / 股价 | 分红率 |
| EV | Enterprise Value | 市值 + 净负债 | 企业价值 |

---

## D.4 收益与风险术语

| 术语 | 全称 | 含义 |
|------|------|------|
| 绝对收益 | Absolute Return | 期末 - 期初的实际金额 |
| 累计收益 | Cumulative Return | $(期末/期初) - 1$ |
| 年化收益 | Annualized Return | 几何年化 |
| 超额收益 | Excess Return | 策略收益 - 基准收益 |
| Alpha | α | CAPM 中扣除市场风险后的"超额" |
| Beta | β | 相对于基准的敏感度 |
| 波动率 | Volatility | 收益的标准差 |
| 下行波动率 | Downside Volatility | 负收益的标准差 |
| 最大回撤 | Max Drawdown, MDD | 历史最高点之后的最大跌幅 |
| 卡玛比率 | Calmar Ratio | 年化收益 / 最大回撤 |
| 夏普比率 | Sharpe Ratio | (收益 - 无风险) / 波动率 |
| 索提诺比率 | Sortino Ratio | (收益 - 无风险) / 下行波动率 |
| 信息比率 | Information Ratio, IR | 超额收益 / 跟踪误差 |
| Omega | Ω | 收益分布的"上下面积比" |
| VaR | Value at Risk | 在险价值（损失分位数） |
| CVaR | Conditional VaR | 条件在险价值（超过 VaR 的平均损失） |
| 跟踪误差 | Tracking Error, TE | 策略与基准收益差的波动率 |

---

## D.5 因子术语

| 术语 | 全称 | 含义 |
|------|------|------|
| 因子 | Factor | 描述股票某种特征的数值 |
| IC | Information Coefficient | 因子与下期收益的相关系数 |
| ICIR | Information Ratio of IC | IC 序列的均值 / 标准差 |
| RankIC | Rank-based IC | 用秩（rank）算的相关系数 |
| 因子分层 | Factor Binning | 按因子值排序分组 |
| 多因子 | Multi-Factor | 多个因子加权合成 |
| 价值因子 | Value Factor | EP, BP, SP 等 |
| 成长因子 | Growth Factor | 营收增速、利润增速 |
| 动量因子 | Momentum Factor | 过去 N 日的收益 |
| 波动率因子 | Volatility Factor | 过去 N 日的波动率 |
| 质量因子 | Quality Factor | ROE, ROA, 负债率 |
| 情绪因子 | Sentiment Factor | 换手率、分析师覆盖、涨跌停次数 |
| 技术因子 | Technical Factor | 价格形态、均线交叉 |
| 基本面因子 | Fundamental Factor | 财务数据派生的因子 |
| 另类因子 | Alternative Factor | 舆情、卫星、电商数据 |

---

## D.6 策略术语

| 术语 | 全称 | 含义 |
|------|------|------|
| 趋势跟踪 | Trend Following | "顺势而为"的策略 |
| 均值回复 | Mean Reversion | "涨多了会跌" |
| 动量策略 | Momentum Strategy | 买过去涨的 |
| 反转策略 | Reversal Strategy | 买过去跌的 |
| 突破策略 | Breakout Strategy | 价格突破关键位 |
| 套利 | Arbitrage | 利用价差回归赚小钱 |
| 统计套利 | Statistical Arbitrage | 基于统计模型的套利 |
| 配对交易 | Pairs Trading | 两只相关性高的股票配对 |
| 跨期套利 | Calendar Spread | 同品种不同月份合约 |
| 跨品种套利 | Inter-Product Spread | 相关品种之间 |
| 网格交易 | Grid Trading | 在固定区间高抛低吸 |
| 海龟交易法 | Turtle Trading | 经典突破策略 |
| 高频交易 | High-Frequency Trading, HFT | 毫秒 / 微秒级决策 |

---

## D.7 回测术语

| 术语 | 全称 | 含义 |
|------|------|------|
| 回测 | Backtest | 用历史数据测试策略 |
| 样本内 | In-Sample, IS | 用于训练 / 调参的数据 |
| 样本外 | Out-of-Sample, OOS | 用于测试的数据 |
| 训练集 | Train Set | 调参用的数据 |
| 验证集 | Validation Set | 中间评估 |
| 测试集 | Test Set | 最终评估（只跑一次） |
| Walk-Forward | Walk-Forward Analysis | 滚动训练 / 测试 |
| 蒙特卡洛 | Monte Carlo | 随机模拟收益序列 |
| 过拟合 | Overfitting | 参数在历史数据上"完美适配"但未来失效 |
| 未来函数 | Look-Ahead Bias | 用未来数据做信号（典型错误） |
| 幸存者偏差 | Survivorship Bias | 只看"现在还在"的股票 |
| 数据挖掘偏差 | Data Snooping | 反复测试直到找到"看起来有效"的策略 |
| 滑点 | Slippage | 实际成交价 vs 信号价 |
| 手续费 | Commission | 券商佣金 |
| 印花税 | Stamp Tax | 卖出时收（中国特色） |
| 冲击成本 | Impact Cost | 大单对市场的影响 |
| 复权方式 | Adjustment | 见 D.2 |
| 撮合 | Matching | 模拟成交时用什么价格 |
| 次日开盘 | Next Day Open | 最保守的撮合方式 |
| 当日收盘 | Same Day Close | 最理想的撮合方式（实际拿不到） |
| VWAP | Volume Weighted Average Price | 成交量加权平均价 |

---

## D.8 量化与系统术语

| 术语 | 全称 | 含义 |
|------|------|------|
| 量化交易 | Quantitative Trading | 把规则写成程序、让程序执行 |
| 程序化交易 | Algorithmic Trading | 程序自动下单 |
| CTA | Commodity Trading Advisor | 商品交易顾问，泛指趋势跟踪基金 |
| 指数增强 | Index Enhancement | 跟踪指数 + 多因子增厚 |
| 阿尔法 | Alpha | 见 D.4 |
| 贝塔 | Beta | 见 D.4 |
| 对冲基金 | Hedge Fund | 灵活做多 / 做空、追求绝对收益的基金 |
| 高频做市 | Market Making | 提供买卖报价，赚点差 |
| 统计因子模型 | Statistical Factor Model | 把收益分解为因子贡献 |
| 风险平价 | Risk Parity | 每个资产贡献相同风险 |
| 凯利公式 | Kelly Criterion | 长期最优下注比例 |
| CTP | Comprehensive Transaction Platform | 上期所的综合交易平台 |
| Pandas | — | Python 数据分析库 |
| NumPy | — | Python 数值计算库 |
| Backtrader | — | Python 回测框架 |
| vnpy | — | 国内最成熟的量化框架 |
| Jupyter | — | 笔记本式开发环境 |
| Anaconda | — | Python 发行版（含大量科学计算包） |

---

## D.9 期货术语

| 术语 | 含义 |
|------|------|
| 主力合约 | 成交量最大的合约 |
| 远月合约 | 较远月份的合约 |
| 近月合约 | 近期月份的合约 |
| 当月连续 | 用主力合约拼接的连续价格 |
| 移仓换月 | 主力合约到期，换到下个月 |
| 升水 | 远月价 > 近月价（Contango） |
| 贴水 | 远月价 < 近月价（Backwardation） |
| 基差 | 现货价 - 期货价 |
| 保证金 | 交易时冻结的资金比例 |
| 平仓 | 了结头寸（买回或卖出原仓） |
| 开仓 | 建立头寸 |
| 多头 | 买入持有（看涨） |
| 空头 | 卖出持有（看跌） |
| 双开 | 新开多头寸 |
| 双平 | 同时平多头寸 |
| 强平 | 亏损超过保证金，被交易所强平 |
| 涨跌停板 | 期货当日的最大涨跌幅 |
| 跳空 | 开 / 高 / 低 / 收四价不平 |
| 日内 | 当日开当日平 |
| 隔夜 | 持仓过夜 |

---

## D.10 期权术语

| 术语 | 全称 | 含义 |
|------|------|------|
| Call | 看涨期权 | 未来以某价买入的权利 |
| Put | 看跌期权 | 未来以某价卖出的权利 |
| 行权价 | Strike Price | 期权约定的价格 |
| 到期日 | Expiry Date | 期权作废的日期 |
| 时间价值 | Time Value | 期权费超过内在价值的部分 |
| 内在价值 | Intrinsic Value | 立即行权的收益 |
| Delta | — | 期权价格对标的价格的敏感度 |
| Gamma | — | Delta 对标的价格的二阶敏感度 |
| Theta | — | 期权价格对时间衰减 |
| Vega | — | 期权价格对波动率的敏感度 |
| Rho | — | 期权价格对利率的敏感度 |
| ITM | In The Money | 价内期权 |
| OTM | Out of The Money | 价外期权 |
| ATM | At The Money | 平价期权 |
| 隐含波动率 | Implied Volatility | 由期权价格反推的"市场认为"的波动率 |
| BS 模型 | Black-Scholes | 经典期权定价模型 |

---

## D.11 资产配置术语

| 术语 | 含义 |
|------|------|
| 资产配置 | 把资金分配到不同类别（股、债、商品、现金） |
| 战略配置 | 长期的目标配置（如 60/40 股债） |
| 战术配置 | 短期的动态调整 |
| 再平衡 | 把配置拨回目标比例 |
| 风险预算 | 把"可以承受的总亏损"分配到不同策略 |
| 美林时钟 | 用"经济周期"分配股、债、商品、现金 |
| 全天候策略 | Bridgewater 的风险平价策略 |
| 贝塔收益 | 由市场风险带来的收益 |
| 阿尔法收益 | 由"主动选择"带来的超额收益 |
| 风格归因 | 把收益分解为"价值 / 成长 / 大盘 / 小盘" |
| 行业归因 | 按行业分解收益来源 |
| Brinson 模型 | 经典的业绩归因模型 |

---

## D.12 心理与行为金融

| 术语 | 含义 |
|------|------|
| 处置效应 | 涨了早卖，跌了不卖 |
| 锚定效应 | 过度依赖第一印象 |
| 羊群效应 | 盲目跟随大众 |
| 过度自信 | 高估自己判断的准确性 |
| 损失厌恶 | 亏损带来的痛苦 > 等额盈利带来的快乐 |
| 短视损失厌恶 | 频繁看盘放大情绪波动 |
| 后悔厌恶 | 错过收益比亏损更痛苦 |
| 心理账户 | 把钱分成不同的"账户"，每账户单独决策 |
| 可得性启发 | 高估容易想起的事件概率 |
| 确认偏误 | 倾向接受符合自己观点的信息 |
| 框架效应 | 同一信息不同表达会改变决策 |

---

## D.13 风控术语

| 术语 | 全称 | 含义 |
|------|------|------|
| 回撤 | Drawdown | 从高点跌下来的幅度 |
| 最大回撤 | Max Drawdown | 历史上的最大跌幅 |
| 恢复期 | Recovery Period | 从回撤最低点回到高点的天数 |
| 单笔止损 | Stop-Loss per Trade | 单笔交易的最大亏损 |
| 总仓位 | Total Position | 当前所有持仓的总市值 / 总资金 |
| 现金比例 | Cash Ratio | 现金 / 总资金 |
| 单只上限 | Position Limit | 单只股票的最大占比 |
| 行业集中度 | Industry Concentration | 同行业股票占比之和 |
| 因子集中度 | Factor Concentration | 同因子暴露的总和 |
| Beta 暴露 | Beta Exposure | 相对市场风险敞口 |
| 止损 | Stop-Loss | 亏损到一定程度强制平仓 |
| 止盈 | Take-Profit | 盈利到一定程度强制平仓 |
| 移动止盈 | Trailing Stop | 跟着最高点移动的止盈 |
| 风险预算 | Risk Budget | 见 D.11 |
| 最大连亏 | Max Consecutive Losses | 最长连续亏损笔数 |

---

## D.14 数据相关术语

| 术语 | 全称 | 含义 |
|------|------|------|
| OHLC | Open/High/Low/Close | K 线四价 |
| OHLCV | Open/High/Low/Close/Volume | K 线 + 量 |
| Tick | Tick | 最小行情单位（一次成交） |
| 1 分钟线 / 5 分钟线 | — | 时间周期的 K 线 |
| 日线 | Daily | 每日收盘 1 根 |
| 周线 | Weekly | 每周收盘 1 根 |
| 月线 | Monthly | 每月收盘 1 根 |
| 前复权 | qfq | Forward Adjustment |
| 后复权 | hfq | Backward Adjustment |
| 不复权 | none | 原始数据 |
| 缺口 | Gap | 跳空高开 / 低开 |
| 实体 | Real Body | 开盘价与收盘价之间的部分 |
| 上影线 | Upper Shadow | 最高价 - max(开盘, 收盘) |
| 下影线 | Lower Shadow | min(开盘, 收盘) - 最低价 |
| K 线形态 | Candlestick Pattern | 单根或多根 K 线组合信号 |
| 锤形线 | Hammer | 下影线长、实体小的反转信号 |
| 吞没形态 | Engulfing | 后一根完全包住前一根 |

---

## D.15 监管与合规

| 术语 | 全称 | 含义 |
|------|------|------|
| CSRC | China Securities Regulatory Commission | 中国证监会 |
| 交易所 | Exchange | 上交所、深交所、北交所、中金所、上期所等 |
| 中登 | China Securities Depository and Clearing | 中国证券登记结算公司 |
| 牌照 | License | 经营资格 |
| 代客理财 | Wealth Management | 帮别人管钱（需牌照） |
| 老鼠仓 | Rat Trading | 内幕交易的隐蔽形式 |
| 操纵市场 | Market Manipulation | 违法 |
| 内幕交易 | Insider Trading | 违法 |
| 程序化交易报备 | Algo Trading Reporting | 大资金程序化交易需要报备 |
| 北向通道额度 | Stock Connect Quota | 沪深港通的每日额度 |
| 投资适当性 | Investor Suitability | 要求风险匹配 |

---

## D.16 数字资产与外汇术语

| 术语 | 含义 |
|------|------|
| BTC | 比特币，最早、最大的加密货币 |
| ETH | 以太坊，智能合约平台 |
| USDT | 与美元 1:1 锚定的稳定币 |
| 交易所 | Binance, Coinbase, OKX 等 |
| 钱包 | Wallet，存币工具 |
| 公链 | Public Blockchain，公开的区块链 |
| 合约 | Contract，智能合约 |
| Layer 2 | 二层扩容 |
| DeFi | 去中心化金融 |
| NFT | 非同质化代币 |
| 现货 | Spot，现货交易 |
| 永续合约 | Perpetual Futures，没有到期日的合约 |
| 资金费率 | Funding Rate，永续合约的多空平衡机制 |
| 爆仓 | Liquidation，亏损超过保证金 |
| 外汇 | Forex，Foreign Exchange |
| 主要货币对 | Major Pairs，含美元的货币对（EUR/USD 等） |
| 交叉盘 | Cross Pair，不含美元的货币对（EUR/GBP 等） |
| 点 | Pip，汇率的最小变动单位 |
| 点差 | Spread，买卖价差 |

---

## D.17 推荐速记表（截图）

```text
+----------------------------------------------+
|            量化最常忘记的 20 个术语           |
+----------------------------------------------+
| T+1 / 涨跌停        | A 股基本规则         |
| qfq / hfq           | 前复权 / 后复权       |
| 滑点 / 冲击成本      | 交易成本的隐藏部分     |
| Alpha / Beta        | CAPM 的两个核心      |
| IC / ICIR           | 因子有效性的度量      |
| 最大回撤 / 卡玛       | 风险调整的两个度量     |
| 凯利公式             | 长期最优下注比例      |
| 风险平价             | 多资产统一风险        |
| Walk-Forward        | 滚动训练测试           |
| 未来函数             | 回测和实盘差距头号杀手 |
| 幸存者偏差           | 只看"活下来"的         |
| 过拟合               | 历史数据上完美适配     |
| 数据挖掘偏差          | 反复测直到"有效"       |
| Double Sharpe       | 相对基准的 Sharpe     |
| 五因子模型            | Fama-French 模型     |
| SMB / HML           | 规模 / 价值因子       |
| RMW / CMA           | 利润 / 投资因子        |
| Brinson             | 业绩归因模型           |
| 美林时钟             | 宏观择时               |
| 全天候策略            | 风险平价的应用         |
+----------------------------------------------+
```

---

## D.18 一句话总结

**做量化的人不需要背下所有术语**，但需要：
1. 知道某个术语大致属于哪个分类（基本面 / 估值 / 风控 / 监管）；
2. 看到它能想起"它的作用是什么"（量化的 / 心理的 / 监管的）；
3. 不会把相近的搞混（T+1 vs T+0，qfq vs hfq，Alpha vs Beta）。
