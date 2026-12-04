# P13 第六十六批：台股实际成交金额

第六十六批补三只台湾本地股票20日实际成交量值，共60行；交易所金额与收盘乘量代理分列，三个工作日休市按日历排除。美股、ADR/GDR与本地股成交池及币种不合并；价差/深度仍缺，台股准入不变，核心0/9、公司完整0/22。

## 台湾本地股实际成交量值

【事实／交易所披露】【计算】2026-09-15至10-15最近20个台湾交易日，共60行，币种新台币，单位为股而非张。直接采用交易所成交金额字段；与上方美股收盘乘量代理分开。

| 载体 | 日均成交股数 | 日均实际金额（百万新台币） | 金额中位数 | 金额最小值 | 来源 |
|---|---|---|---|---|---|
| [2330-TW](../../companies/2330-TW.md) | 25,344,492.65 | 63,055.59 | 55,786.01 | 36,107.48 | [9月报](https://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date=20260901&stockNo=2330)、[10月报](https://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date=20261001&stockNo=2330) |
| [3443-TW](../../companies/3443-TW.md) | 1,550,353.50 | 11,869.97 | 11,542.01 | 3,120.51 | [9月报](https://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date=20260901&stockNo=3443)、[10月报](https://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date=20261001&stockNo=3443) |
| [3661-TW](../../companies/3661-TW.md) | 2,780,948.95 | 10,768.06 | 9,982.23 | 3,595.36 | [9月报](https://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date=20260901&stockNo=3661)、[10月报](https://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date=20261001&stockNo=3661) |

[交易所日历](https://www.twse.com.tw/holidaySchedule/holidaySchedule?response=json&queryYear=115)列明9月25日、9月28日、10月9日休市；周末另排除。本地窗口从9月15日起，美股窗口从9月18日起，不作同窗或同币种排名。数据及日历采集2026-10-16。

统计包括一般、零股、盘后定价与钜额交易，不含拍卖、标购。实际金额与收盘乘量日均代理的相对差分别为2330 −0.0587%、3443 +0.3425%、3661 −0.0833%，该差不是双边价差。全日成交金额不证明连续时段订单深度，未将本地成交量乘凭证比例后与ADR/GDR合并。三只本地股成交金额已取得，完整流动性仍未通过，准入继续暂不交易。

精确原始行、月报字段、统计注释及计算见`tasks/results/p13-sixty-sixth-batch-twse.json`（仓库记录）。

