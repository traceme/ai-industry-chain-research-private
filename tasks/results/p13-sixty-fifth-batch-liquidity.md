# 证券成交样本与流动性缺口

更新：2026-10-16。用途：按具体证券载体核对成交样本；不调整账户准入，不据此判断价格是否合适。22家公司全部载体和业务纯度仍在研究范围内。

## 样本与计算口径

本批取得14个美股载体各20个日线样本，统一窗口2026-09-18至2026-10-15，共280行。数据为Nasdaq发布的未复权OHLC及成交量；使用接口返回的成交量口径，不假定为单一交易场所的份额。日均成交金额代理＝各日收盘价×当日成交量之和÷20，不是逐笔真实成交额。中位数和最小值用于呈现窗口内分布，不代表压力情景可执行规模。

【边界】本批所有样本有正成交量，只能证明这些日线有成交记录，不能证明日内连续报价、从未停牌或任何金额均可执行。美元载体与本地股分池，ADS不换成普通股数量后相加。跨来源成交量可能因统计时点和口径不同而有差异，本表不混接不同数据商。

## 二十日成交样本

| 载体 | 市场／证券单位 | 日均成交量（单位） | 日均金额代理（百万美元） | 金额代理中位数 | 金额代理最小值 | 正量日线 | 来源 |
|---|---|---|---|---|---|---|---|
| [TSM](../../companies/2330-TW.md) | NYSE／ADS | 10,450,350.40 | 4,709.98 | 4,307.77 | 3,449.34 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/TSM/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [APLD](../../companies/APLD.md) | Nasdaq／普通股 | 23,532,576.00 | 572.35 | 537.45 | 356.48 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/APLD/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [ASML](../../companies/ASML.md) | Nasdaq／纽约登记普通股 | 1,516,126.20 | 2,659.13 | 2,473.32 | 1,399.08 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/ASML/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [AVGO](../../companies/AVGO.md) | Nasdaq／普通股 | 23,045,154.50 | 8,225.31 | 7,656.40 | 5,735.09 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/AVGO/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [CAMT](../../companies/CAMT.md) | Nasdaq／普通股 | 498,464.10 | 73.11 | 56.23 | 26.43 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/CAMT/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [CDNS](../../companies/CDNS.md) | Nasdaq／普通股 | 2,424,675.75 | 792.59 | 784.44 | 450.98 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/CDNS/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [CEG](../../companies/CEG.md) | Nasdaq／普通股 | 4,163,573.70 | 1,155.70 | 944.38 | 441.32 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/CEG/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [MRVL](../../companies/MRVL.md) | Nasdaq／普通股 | 20,265,416.50 | 5,377.84 | 5,017.09 | 3,164.95 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/MRVL/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [NRG](../../companies/NRG.md) | NYSE／普通股 | 3,204,492.25 | 326.80 | 294.31 | 233.52 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/NRG/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [ONTO](../../companies/ONTO.md) | NYSE／普通股 | 916,032.60 | 257.76 | 229.35 | 114.33 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/ONTO/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [SNPS](../../companies/SNPS.md) | Nasdaq／普通股 | 2,657,121.60 | 1,230.45 | 1,157.02 | 559.59 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/SNPS/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [TLN](../../companies/TLN.md) | Nasdaq／普通股 | 1,181,224.90 | 402.80 | 365.51 | 139.58 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/TLN/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [VST](../../companies/VST.md) | NYSE／普通股 | 7,408,399.35 | 1,110.80 | 946.00 | 502.80 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/VST/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [WULF](../../companies/WULF.md) | Nasdaq／普通股 | 32,713,235.00 | 472.40 | 428.04 | 205.90 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/WULF/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |

## 报价与其他载体缺口

14份同次Nasdaq摘要的买卖价和报价量均为N/A；其Average Volume未说明期间，不替代上表统一窗口。精确成交额、买卖价差、订单深度及日内连续性保留未核实，本批不标完整流动性通过。

DSCSY、LSRCY、BESIY的Nasdaq历史/摘要接口均未提供数据。接口的“Symbol not exists”仅说明此接口不支持，不作为证券不存在、终止或零成交的证据；三者已核凭证比例和OTC准入待确认状态保留，须另取对应市场数据。台股、日股、韩股、A股、欧洲本地股、Camtek以色列线及世芯GDR等仍分别待核，不用美股读数覆盖另一市场。

## 证据与复核

34次接口请求、原始响应哈希、280行日线与逐日计算见`tasks/results/p13-sixty-fifth-batch-liquidity.json`（仓库原始记录）。Nasdaq网页与API同源，不视为独立来源。历史页面为可读入口，数字以保存的API响应为准；研究时点为10月15日完整交易日，访问日为10月16日。

后续补对应载体实际成交额、同一时点双边报价与订单量，检查报价时间及市场状态；若只能取得代理，应保留代理标签。业务纯度、公司正常化现金流和估值验收独立进行。
