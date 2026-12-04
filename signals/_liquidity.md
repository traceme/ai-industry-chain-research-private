# 证券成交样本与流动性缺口

更新：2026-10-16。用途：按具体证券载体核对成交样本；不调整账户准入，不据此判断价格是否合适。22家公司全部载体和业务纯度仍在研究范围内。

## 样本与计算口径

本批取得14个美股载体各20个日线样本，统一窗口2026-09-18至2026-10-15，共280行。数据为Nasdaq发布的未复权OHLC及成交量；使用接口返回的成交量口径，不假定为单一交易场所的份额。日均成交金额代理＝各日收盘价×当日成交量之和÷20，不是逐笔真实成交额。中位数和最小值用于呈现窗口内分布，不代表压力情景可执行规模。

【边界】本批所有样本有正成交量，只能证明这些日线有成交记录，不能证明日内连续报价、从未停牌或任何金额均可执行。美元载体与本地股分池，ADS不换成普通股数量后相加。跨来源成交量可能因统计时点和口径不同而有差异，本表不混接不同数据商。

## 二十日成交样本

| 载体 | 市场／证券单位 | 日均成交量（单位） | 日均金额代理（百万美元） | 金额代理中位数 | 金额代理最小值 | 正量日线 | 来源 |
|---|---|---|---|---|---|---|---|
| [TSM](../companies/2330-TW.md) | NYSE／ADS | 10,450,350.40 | 4,709.98 | 4,307.77 | 3,449.34 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/TSM/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [APLD](../companies/APLD.md) | Nasdaq／普通股 | 23,532,576.00 | 572.35 | 537.45 | 356.48 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/APLD/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [ASML](../companies/ASML.md) | Nasdaq／纽约登记普通股 | 1,516,126.20 | 2,659.13 | 2,473.32 | 1,399.08 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/ASML/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [AVGO](../companies/AVGO.md) | Nasdaq／普通股 | 23,045,154.50 | 8,225.31 | 7,656.40 | 5,735.09 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/AVGO/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [CAMT](../companies/CAMT.md) | Nasdaq／普通股 | 498,464.10 | 73.11 | 56.23 | 26.43 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/CAMT/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [CDNS](../companies/CDNS.md) | Nasdaq／普通股 | 2,424,675.75 | 792.59 | 784.44 | 450.98 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/CDNS/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [CEG](../companies/CEG.md) | Nasdaq／普通股 | 4,163,573.70 | 1,155.70 | 944.38 | 441.32 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/CEG/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [MRVL](../companies/MRVL.md) | Nasdaq／普通股 | 20,265,416.50 | 5,377.84 | 5,017.09 | 3,164.95 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/MRVL/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [NRG](../companies/NRG.md) | NYSE／普通股 | 3,204,492.25 | 326.80 | 294.31 | 233.52 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/NRG/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [ONTO](../companies/ONTO.md) | NYSE／普通股 | 916,032.60 | 257.76 | 229.35 | 114.33 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/ONTO/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [SNPS](../companies/SNPS.md) | Nasdaq／普通股 | 2,657,121.60 | 1,230.45 | 1,157.02 | 559.59 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/SNPS/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [TLN](../companies/TLN.md) | Nasdaq／普通股 | 1,181,224.90 | 402.80 | 365.51 | 139.58 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/TLN/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [VST](../companies/VST.md) | NYSE／普通股 | 7,408,399.35 | 1,110.80 | 946.00 | 502.80 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/VST/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |
| [WULF](../companies/WULF.md) | Nasdaq／普通股 | 32,713,235.00 | 472.40 | 428.04 | 205.90 | 20／20 | [Nasdaq日线](https://api.nasdaq.com/api/quote/WULF/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100) |

## 台湾本地股实际成交量值

【事实／交易所披露】【计算】2026-09-15至10-15最近20个台湾交易日，共60行，币种新台币，单位为股而非张。直接采用交易所成交金额字段；与上方美股收盘乘量代理分开。

| 载体 | 日均成交股数 | 日均实际金额（百万新台币） | 金额中位数 | 金额最小值 | 来源 |
|---|---|---|---|---|---|
| [2330-TW](../companies/2330-TW.md) | 25,344,492.65 | 63,055.59 | 55,786.01 | 36,107.48 | [9月报](https://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date=20260901&stockNo=2330)、[10月报](https://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date=20261001&stockNo=2330) |
| [3443-TW](../companies/3443-TW.md) | 1,550,353.50 | 11,869.97 | 11,542.01 | 3,120.51 | [9月报](https://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date=20260901&stockNo=3443)、[10月报](https://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date=20261001&stockNo=3443) |
| [3661-TW](../companies/3661-TW.md) | 2,780,948.95 | 10,768.06 | 9,982.23 | 3,595.36 | [9月报](https://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date=20260901&stockNo=3661)、[10月报](https://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date=20261001&stockNo=3661) |

[交易所日历](https://www.twse.com.tw/holidaySchedule/holidaySchedule?response=json&queryYear=115)列明9月25日、9月28日、10月9日休市；周末另排除。本地窗口从9月15日起，美股窗口从9月18日起，不作同窗或同币种排名。数据及日历采集2026-10-16。

统计包括一般、零股、盘后定价与钜额交易，不含拍卖、标购。实际金额与收盘乘量日均代理的相对差分别为2330 −0.0587%、3443 +0.3425%、3661 −0.0833%，该差不是双边价差。全日成交金额不证明连续时段订单深度，未将本地成交量乘凭证比例后与ADR/GDR合并。三只本地股成交金额已取得，完整流动性仍未通过，准入继续暂不交易。

精确原始行、月报字段、统计注释及计算见`tasks/results/p13-sixty-sixth-batch-twse.json`（仓库记录）。

## 报价与其他载体缺口

14份同次Nasdaq摘要的买卖价和报价量均为N/A；其Average Volume未说明期间，不替代上表统一窗口。精确成交额、买卖价差、订单深度及日内连续性保留未核实，本批不标完整流动性通过。

DSCSY、LSRCY、BESIY的Nasdaq历史/摘要接口均未提供数据。接口的“Symbol not exists”仅说明此接口不支持，不作为证券不存在、终止或零成交的证据；三者已核凭证比例和OTC准入待确认状态保留，须另取对应市场数据。三只台股的实际成交额见上节；其余日股、韩股、A股、欧洲本地股、Camtek以色列线及世芯GDR等仍分别待核，不用美股读数覆盖另一市场。

## 证据与复核

34次接口请求、原始响应哈希、280行日线与逐日计算见`tasks/results/p13-sixty-fifth-batch-liquidity.json`（仓库原始记录）。Nasdaq网页与API同源，不视为独立来源。历史页面为可读入口，数字以保存的API响应为准；研究时点为10月15日完整交易日，访问日为10月16日。

后续补对应载体实际成交额、同一时点双边报价与订单量，检查报价时间及市场状态；若只能取得代理，应保留代理标签。业务纯度、公司正常化现金流和估值验收独立进行。

## 2026-10-16 补核：BESIY月度成交样本

【事实／成交统计·第三方】[BNY月度成交表](https://www.adrbny.com/directory/dr-details/_jcr_content/root/drDetailsComponent.overview.overview.073320103.html)（访问2026-10-16；页面未列数据发布时间）标注由FactSet提供，以下为2026年7至9月BESIY／OTC凭证单位的原值。银行承载不等于交易所独立核验；与本账本Nasdaq二十日日线及本地BESI成交池分开。

### BESIY三个月成交量

| 月份 | 月成交量（份） | 日均成交量（份） |
|---|---:|---:|
| 2026-07 | 292,913 | 13,314 |
| 2026-08 | 233,724 | 11,130 |
| 2026-09 | 269,362 | 12,827 |

【边界】日均数量直接采用页面值，不反推精确交易日数；未取得逐日成交额、买卖价差及盘口深度，不用月末价格乘整月成交量冒充实际成交额。本批关闭“没有任何OTC成交样本”的局部缺口，完整流动性核验仍未通过，OTC账户准入仍待确认。

## 2026-10-16 补核：BESIY报价与股数日期

【事实／平台报价样本】通过Reader取得[OTC报价页](https://www.otcmarkets.com/stock/BESIY/quote)正文，页面标注买卖报价时点为2026-10-15 05:00pm；取得的正文未标时区，不自行换算。采集2026-10-16，两次读取内容相同，属于同一快照。浏览器直连失败，未验证可执行盘口；平台报价也不等于发行人财务披露。

### BESIY报价与股数日期对照

| 字段 | 页面值或计算 | 适用边界 |
|---|---|---|
| 买价／卖价 | 184.00／184.99美元 | 同一页首时点的报价样本；非持续价差 |
| 名义价差 | 0.99美元；中间价184.495美元，价差约0.537% | （卖价−买价）÷中间价；未计费用或冲击成本 |
| 报价数量 | 原文1 x 1 | 未核单位，不推断为1股或100股 |
| 市值与股数日期 | 市值14,116,540,468，标2026-10-15；底层股数76,309,749，标2021-12-31 | 日期不同，不作同日资本结构 |

【事实／数据质量】报价页Level 2仍含“>year”及未标年份的03/16，数量列为空，价格与页首明显不一致；不合并为当前深度。[证券详情页](https://www.otcmarkets.com/stock/BESIY/security)明确上述股数是非美市场底层证券股数，并另列2012-03-31流通股数量；不把底层股数当在美凭证存续数。两页同源，不增加独立证据数。

【计算／估值边界】184.99×76,309,749＝14,116,540,467.51，四舍五入与页面市值相同。这只确认算术匹配，不能证明平台内部计算方法，也不确认2021股数仍有效。该市值不用于更新当前EV；美元BESIY与欧元本地BESI继续分列。

【本次更新】此前“价差未核实”现在细分为：已取得单次页面报价样本及可复算的名义价差；持续价差、可执行数量、实际日均成交额和有效深度仍缺。旧月度数量不升级为金额。BESIY法律称谓、账户准入、产品验收现金及完整估值继续待核。后续优先取得同一时点的有效买卖数量及连续成交金额；若页面仍混用旧字段，保持未核实。原始读取边界见`tasks/results/p13-eighty-eighth-batch-besiy.json`。

