# 信息源清单

原则：优先高频、硬数据、被低估的公开源。软性新闻排最后。所有引用带 URL 与日期。

## 高频硬数据（月度或更快）
- 台湾上市公司月度营收公告：台积电、日月光、欣兴、台光电、金像电、纬颖、广达、鸿海。来源 MOPS 公开资讯观测站。封装、CCL、PCB、服务器的最快公开信号。
- 韩国半导体出口数据：MOTIE 月度与海关 10 日数据。存储周期最快信号。
- TrendForce / DRAMeXchange 合约价与报价。存储价格。
- 日本 SEAJ 半导体设备销售额；SEMI 全球设备出货。
- 美国 EIA 电力数据；FERC 并网排队数据；各公用事业 IRP。

## 季度：财报与纪要
- 交期与"售罄至"表述：GE Vernova、Siemens Energy、Vertiv、ASML 积压订单、SK Hynix、Micron、TSMC CoWoS 产能表述、Hanmi Semiconductor 订单。
- 需求锚：微软、谷歌、亚马逊、Meta、Oracle 资本开支指引；OpenAI、Stargate 等承诺。
- 监管文件全文检索：SEC EDGAR、巨潮资讯、港交所、日本 TDnet、韩国 DART。

## 结构与估值
- 公司 IR 材料、年报中的产能与客户披露。
- 估值快照：美股用本机 stock-data skill，A股与港股用 stock-data-cn skill。

## 中文二级研究
- 知乎、雪球、公众号的产业链梳理。委托人投放到 sources/inbox/，研究人员整理后归档到 sources/archive/。
- 已归档：知乎《AI 产业链全景研究》臭咪，2026-08-30，https://zhuanlan.zhihu.com/p/2077355512505673051 。8.9 万字，三层结构加 22 章加附录。可信度低（二级媒体转引），用作共识快照与待核验清单。见 docs/DESIGN.md 第 6 节与 signals/2026-10-09-seed-zhihu-consensus.md。

## 获取方法
- 网页：WebSearch、WebFetch；被拦截时用 browser-act stealth-extract；再不行请委托人贴文。
- 知乎：Jina、stealth-extract、无头浏览器全部被拦截。可行路径：委托人在 Chrome 中打开并登录该页面，本地浏览器工具 对该标签页执行 save as "only html" 到 scratchpad，再解析 .Post-RichTextContainer。落盘有数秒延迟。

## 免费替代源（2026-10-10 委托人决定）

历史记录：2026-10-09 曾列 8 个付费采购项（TrendForce、LightCounting、Mercury Research、SEMI、Wood Mackenzie），对应 8 个指标行；委托人 2026-10-10 决定不采购，改用免费数据源；原清单见 git 提交 1b1504e 的 sources.md 与 docs/2026-10-10-free-sources-plan.md。

### 原则

1. 替代指标行要回答的决策问题，先由判读规则反推最小字段，再找免费源。
2. 来源优先级为官方统计、公司一手披露、行业机构免费新闻稿与公开摘要、仅作线索的二级媒体，二级媒体不作关键数字的唯一来源。
3. 显式记录原口径、替代口径、丢失字段及判读规则变化，代理必须标「代理」，替代不到的字段继续记「未取」或「未知」。
4. 只用公开或免费注册且条款允许研究引用的来源，不用泄露报告、付费全文转载、快照或镜像绕过付费墙，机构免费稿标「公开摘要」、公司引用标「转述」且不算独立证据。
5. 不放松零售价不代合约价、分部收入不代颗数份额、预测不代实绩、合同电力不代已上线算力的边界，每个读数注明主张性质、数据期与发布日。

### 映射表

| 指标行 | 原付费源 | 免费主源（完整 URL） | 备用源（完整 URL） | 口径降级一句 | 首个读数（数值、数据期、发布日、主张性质） | 可替代程度 | 状态 |
|---|---|---|---|---|---|---|---|
| C05-3 | TrendForce | https://www.samsung.com/global/ir/ | https://english.motir.go.kr/eng/article/EATCLdfa319ada/2743/view（仅行业背景） | 产品/产能声明作方向观察，同代供需表不可还原 | Samsung 2026Q2 演示「Scaled up HBM4 sales」（来源：https://images.samsung.com/is/content/samsung/assets/global/ir/docs/2026_2Q_conference_eng.pdf，2026-07-30 发布；实绩）；Micron FY2026Q4 净资本开支 107.7 亿美元（来源：https://www.sec.gov/Archives/edgar/data/723125/000072312526000018/a2026q4ex991-pressrelease.htm，2026-09-30 发布；实绩，集团代理） | 部分 | 部分读数 |
| C06-3 | TrendForce | https://doc.irasia.com/listco/hk/lenovo/interim/2027/int1q.pdf（2026-08-13） | https://www.sec.gov/Archives/edgar/data/723125/000072312526000015/mu-20260528.htm | 集团/OEM 存货天数代理，CSP 未知 | Lenovo 63.69 天（数据期截至 2026-06-30；来源：https://doc.irasia.com/listco/hk/lenovo/interim/2027/int1q.pdf，2026-08-13 发布；实绩派生，集团整机代理） | 部分 | 部分读数 |
| C30-1 | LightCounting | https://static.cninfo.com.cn/finalpage/2026-08-22/1225491753.PDF | https://static.cninfo.com.cn/finalpage/2026-08-25/1225499406.PDF | 混合ASP及财务代理不能确认同规格量价 | 中际旭创光模块 2026H1 ASP 2,177.74 元/只（来源：https://static.cninfo.com.cn/finalpage/2026-08-22/1225491753.PDF，2026-08-22 发布；实绩派生，混合 ASP 代理） | 部分 | 部分读数 |
| C30-6 | LightCounting | https://lightcounting.com/newsletter/en/july-2026-cloud-data-center-optics-385 | https://www.delloro.com/news/ipodwdm-market-forecast-to-grow-at-27-percent-cagr/ | 公开预测与投产原话；实际端口未取 | LightCounting 2026 全年以太网模块销售额增长预测由 65%（刊期 2026-04）上修至 73%（刊期 2026-07）（来源：https://www.lightcounting.com/newsletter/en/april-2026-market-forecast-379；https://lightcounting.com/newsletter/en/july-2026-cloud-data-center-optics-385，2026-10-10 核验，发布日未取；公开摘要｜预测） | 部分 | 部分读数 |
| C39-2 | TrendForce | https://www.compeq.com.tw/accomplishments01_1.php | https://www.iteqcorp.com/investor-relations/monthly-revenues/ | 月营收与公司利用率仅为代理，规格交期表缺失 | 华通 2026-09 月营收 8,617,380 千新台币、同比 +15.02%（来源：https://www.compeq.com.tw/accomplishments01_1.php，2026-10-10 核验，发布日未取；实绩自结） | 部分 | 部分读数 |
| C68-3 | SEMI | https://www.semi.org/en/news-media-press-releases | https://www.prnewswire.com/ | 缺地区细表及历史 | 2026Q1 CAE 收入 2,018.4 百万美元、同比 +15.5%、滚动四季 +13.1%（来源：https://www.semi.org/en/semi-press-release/esd-alliance-reports-electronic-system-design-industry-posts-5.7-billion-dollars-in-revenue-in-q1-2026，2026-07-13 发布；公开摘要，实绩统计） | 部分 | 季度待发布 |
| C49-1 | Wood Mackenzie | https://fred.stlouisfed.org/data/PCU335311335311 | https://www.census.gov/manufacturing/m3/currentdata.html | 美国行业价格、积压代理，不能恢复同规格报价 | PPI 2026-08 475.065（来源：https://fred.stlouisfed.org/series/PCU335311335311，2026-09-10 发布；实绩） | 部分 | 部分读数 |
| C03-5 | Mercury Research | https://ir.amd.com/financial-information/financial-results | https://www.intc.com/financial-info/financial-results | 两家公司分部收入占比，非全球 x86 颗数或收入份额 | AMD Data Center 收入 6,718 百万美元（数据期 2026Q2；来源：https://www.sec.gov/Archives/edgar/data/2488/000000248826000123/amd-20260627.htm，2026-08-05 发布；实绩） | 部分 | 部分读数 |

### 接入方法

1. 周扫描按 signals/_scan-list.md 新来源列取数。
2. 派生读数按口径列写明的公式计算，并写出输入来源。
3. 公开摘要与转述按标注入库，不算独立证据。
4. 不可替代字段继续记未取或未知，不以代理数填补。

若委托人日后自行取得合法授权的付费材料，仍可按 sources/inbox/paid/README.md 投放，凭证与原件不入库。

## 2026-10-16 补充：美股成交日线

- [Nasdaq历史行情](https://www.nasdaq.com/market-activity/stocks/asml/historical)：按证券逐个读取；公开页面可能无表格，[公开接口示例](https://api.nasdaq.com/api/quote/ASML/historical?assetclass=stocks&fromdate=2026-09-15&todate=2026-10-15&limit=100)返回OHLC与成交量。日期参数使用YYYY-MM-DD；检查响应状态、symbol、日期、数量和完整日，不以HTTP 200代替有效数据。
- 原始价格与成交量逐日相乘只能得到成交金额代理；不称实际成交额。摘要Average Volume未标期间时不与自算窗口混用。OTC接口不支持不证明证券不存在。具体记录见signals/_liquidity.md与tasks/results/p13-sixty-fifth-batch-liquidity.json。

### 2026-10-16 台湾本地成交量值

[TWSE个股日成交资讯](https://www.twse.com.tw/zh/trading/historical/stock-day.html)按月提供成交股数、成交金额及统计范围，单位元、股。第六十六批覆盖2330、3443、3661最近20个本地交易日；休市日按[官方日历](https://www.twse.com.tw/holidaySchedule/holidaySchedule?response=json&queryYear=115)核对。网页与API同源，直接金额不与收盘乘量代理混接，不据此推定价差或订单深度。
