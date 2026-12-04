# P13 第二十四批：液冷、备电与核燃料

2026-10-16。第二十四批补液冷型号/工况与合格出货边界、UPS/BBU/缓冲拆分、核燃料量价/现金与正式合同；五行应取人工复核回写。累计144行（应取133、主动补核11），234项应取仍101项待审；当前49有读数/205部分/50未取/3待发布。

### CDU型号、工况与交期分开

【事实／厂商规格】Nautilus（未上市）的[EcoCore RCD原PDF](https://nautilusdt.com/wp-content/uploads/EcoCore_RCD_ProductDataSheet_091826-3.pdf)和[EcoCore FCD原PDF](https://nautilusdt.com/wp-content/uploads/FCD_DataSheet_091026.pdf)（均10月16日读取、2026版权，未标正式发布日期）物理第1页已目视核对：RCD最高3,900kW、最大TCS流量4,875LPM、ATD为3°C，最大流量时可用压差3.2bar；FCD标题最高4.1MW，但额定表分别为双泵3,200kW/3°C、单泵2,100kW/2°C，流量基准1.5LPM/kW。ATD是技术侧与设施侧供水温差，不是绝对供水温度。不能把4.1MW与2°C拼成额定工作点，也不能把标题最大值直接用于供应商同规格比较。

【事实／历史交期主张】[2025年10月14日公司文章](https://nautilusdt.com/in-the-news/all-news/blog/speed-without-sacrifice-how-nautilus-achieves-12-week-cdu-deliveries/)称从首次接洽到首台交付12—16周，后续每两周发运。此为历史公司主张，未配当前RCD/FCD型号、冷却液、绝对供水温度、数量、交货地和净报价；不能因本次重读改写为2026年新报价。C57-1维持部分读数。

### 液冷生产、出货与未来量产分开

【事实／公司生产主张】CoolIT（未上市）[2026年2月25日公告](https://www.coolitsystems.com/resources/news/coolit-25-years-liquid-cooling/)称当时每月生产数百台CDU、数千件机柜歧管和数万套服务器冷板液路；三个计数单位不同，不能相加或推算精确季度销量。[制造页（10月16日读取，无更新日）](https://www.coolitsystems.com/manufacturing/)列漏液及功能测试流程，不能代替具名客户合格验收。公告计划在加拿大、中国和越南扩产，尚缺逐厂新增合格产能与当季出货数。

【事实／计划】Vertiv（VRT，NYSE）[7月21日Tognana公告](https://investors.vertiv.com/news/news-details/2026/Vertiv-Expands-Global-Manufacturing-Capacity-for-AI-Ready-Data-Center-Cooling-Solutions/default.aspx)预计区域冷水机产能到2026年末翻倍，新测试实验室于2027年初完成；产品是chiller，不是已兑现的CDU产能翻倍。公告日期可在[公司新闻索引](https://investors.vertiv.com/news/)核对。

【事实／公司出货主张及计划】台达电子（2308，台湾本地载体暂不交易）[资料中心中文栏目](https://www.deltaww.com/zh-TW/products/data-center)内3月27日文章称GoCool 3MW CDU正式出货，但不披露季度数量；10月15日OCP文章展示Project Deschutes Open，规格为3°C接近温差下最高2MW、最高500GPM、可用压力80psi，量产计划为2027Q1。展示规格与计划量产不得计入当季合格交付。C57-2仍缺同型号季度CDU台数、冷板液路套数及客户认证/验收配对。

### 液冷预测分母与实际收入核对

【共识／机构预测】[TrendForce 2026年8月17日公开摘要](https://www.trendforce.com/presscenter/news/20260817-13183.html)把AI芯片液冷渗透率列为2025约33%、2026预计53%、2027接近60%；同文Google超过80%采用液冷的分母是其AI服务器。NVIDIA GB/VR机架方案2026出货翻倍、2027增逾30%均为预测，不能当三期实际交付，更不能把两个分母拼接。

【事实／集团实绩】[Vertiv 7月29日Q2公告](https://investors.vertiv.com/news/news-details/2026/Vertiv-Reports-Strong-Second-Quarter-2026-with-Diluted-EPS-Growth-of-53-Adjusted-Diluted-EPS-Growth-of-60-Raises-Full-Year-2026-Guidance-Across-All-Key-Metrics/default.aspx)销售额3,274百万美元，同比24%，其中有机18%、并购5%、汇率1%。公告未给可配上述渗透率的液冷独立季度收入；集团销售不替代CDU或冷板兑现。C57-6由有读数改部分：有带日期的预测基线，但完整同口径预测修订链与实际液冷收入对照未齐。

### UPS、BBU与机柜缓冲的产品边界

【事实／厂商规格及认证主张】台达[2026年4月20日北美公告](https://www.delta-americas.com/en-US/news/40160)的DPM Gen-2 UPS为250—2,500kVA、415V/480V配置，双变换效率最高97.5%，可扩展至20MW的N+1配置；kVA不能在缺功率因数时直接当kW。UZR3锂电柜的UL1973认证、UL9540A试验及与该UPS组合后的UL9540认证，均为公司陈述，本批未独立核验证书；UZR3-S为满足NFPA855大规模火灾试验要求而推出，不据此认定已经认证。

【事实／展示规格】[台达中文栏目](https://www.deltaww.com/zh-TW/products/data-center)内3月17日GTC文章列每架80kW BBU、合计480kW；10月2日DCW Asia文章列660kW电源架构、480kW BBU并搭配铝质电容器。这里480kW是电池备援功率，不是480kWh，也不是电容器独立功率；原文未给可比较的缓冲时长、循环寿命和电容额定参数。

【核验限制】旧GTC入口本次跳到通用解决方案页；另一个UPS原PDF入口404。缓存摘要所见20kW/15秒或其他时长未在可用原文证实，不写入规格表。上述UPS、BBU、机柜缓冲分别保留持续时间、寿命、同配置净价、交期及独立认证缺口。C58-1由本周未取改部分读数；产品展示不证明同规格短缺、批量交付或利润兑现。

### Urenco三期现金与实现价格边界

【事实／集团实绩】Urenco（未上市集团）[2026年3月12日全年公告](https://www.urenco.com/news/global/2026/full-year-2025-audited-results)将2025收入增长归因于实现价格提高，但未披露固定浓缩等级、交货地和合同期限的绝对SWU售价或同客户续约净价。[8月12日半年报原PDF第5、16页](https://www.urenco.com/cdn/uploads/supporting-files/Urenco_Interim_Report_2026_120826.pdf)分别列经营活动产生现金和扣税后经营净现金，以下统一为百万欧元；2025H2由全年减H1计算，属于连续半年序列，不是季度序列。

| 期间 | 收入 | 税前经营活动产生现金 | 所得税现金 | 经营净现金 | 固定资产及无形资产现金投入 | 净现金减该投入 |
|---|---:|---:|---:|---:|---:|---:|
| 2025H1 | 830.4 | 384.1 | 49.3 | 334.8 | 224.9 | 109.9 |
| 2025H2（差额计算） | 1,265.8 | 663.3 | 79.4 | 583.9 | 386.3 | 197.6 |
| 2026H1 | 645.4 | 220.4 | 53.6 | 166.8 | 259.2 | -92.4 |

【口径／推断】2026H1摘要的220.4是税前现金，扣税53.6后为166.8；资本开支摘要251.4与现金投入259.2相差7.8，原注解释为资本应计款减少。上表没有把融资现金中的利息支出当经营现金，也没有将扩产开支全部视为维护开支；最后一列不是正常化FCFF。H1收入下降部分受交付移至下半年影响，不单独证明售价下降。

【事实／供给节点】同一半年报称既有美国扩产项目约三分之二新级联已安装上线，整体预计2027年完成；Almelo为厂房建成、Gronau为首批离心机安装。扩产计划已由全年公告的全球新增250万SWU更新为至2036年新增460万SWU，不能两者相加，也不能当全部已认证产出。仍缺同客户实际交付与现金配对。

### Centrus浓缩服务量价与合同现金分开

【事实／实绩】Centrus Energy（LEU，NYSE）[2026年2月11日10-K](https://www.sec.gov/Archives/edgar/data/1065059/000162828026007117/leu-20251231.htm)披露2025年SWU销量同比增23%、平均价格降1%；其中32.8百万美元SWU收入以铀实物对价确认，不能全当现金收款。[8月6日签署的Q2 10-Q](https://www.sec.gov/Archives/edgar/data/1065059/000162828026053863/leu-20260630.htm)和[8月5日业绩公告](https://centrusenergy.gcs-web.com/node/21021)分别给出以下口径（金额百万美元）：

| 期间 | SWU收入 | 铀收入 | LEU分部收入 | SWU销量同比 | SWU平均售价同比 | SWU平均单位成本同比 |
|---|---:|---:|---:|---:|---:|---:|
| 2026Q2 | 100.0 | 53.4 | 153.4 | −23% | ＋3% | ＋13% |
| 2026H1 | 141.6 | 56.4 | 198.0 | −31% | ＋16% | ＋23% |

【口径／计算】H1包含Q2，不构成两期连续序列。分部增长主要受铀收入增加影响，不能当SWU收费增长；平均售价变化亦不等于同客户续约价。H1集团经营净现金−16.7、资本支出现金94.8，两者差−111.5百万美元；上年H1分别89.3、5.7、83.6。原文230百万美元现金流入包括客户款和投资收益，不全是客户回款；财务现金不是项目纯度证明。

【事实／合同状态截至申报日】该10-Q披露DOE于6月30日将Option 1b改为7—9月三个月维护/储存、不生产HALEU，固定价格15百万美元；当时DOE不拟继续行使其余选项，公司正洽谈未来商业运营安排。期满本身不证明已经转换商业生产。该旧运营合同与扩产资助属于不同合同，不能混为全部HALEU停产或扩产项目取消。

【事实／正式合同与未来交付】[8月6日X-energy公告](https://www.centrusenergy.com/news/centrus-energy-signs-leu-and-haleu-supply-agreement-with-x-energy/)为已签LEU/HALEU正式供货合同，含客户预付款安排；网页元数据8月10日不替代正文公告日。[9月9日Radiant](https://investors.centrusenergy.com/news-releases/news-release-details/centrus-and-radiant-announce-long-term-partnership-domestic)与[9月17日Antares](https://investors.centrusenergy.com/news-releases/news-release-details/centrus-and-antares-sign-multi-year-haleu-supply-contract)公告均为正式多年HALEU合同，含预付款，计划本十年末前开始交付。不能继续一概称意向，也不能把条款当现金已收或本季合格产量。本批截至10月16日读取[IR新闻索引](https://investors.centrusenergy.com/news-releases)及定向检索，未取得9月底后旧级联转商业运行的完整协议/产出证据，不能由查不到推断未发生。

【待核验】C53-1由本周未取改部分：两家公司已有量价方向、集团现金和交付节点证据，但固定浓缩等级/地点/期限的净实现价、同客户续约、实际交货与收款仍未齐；两家币种、商业浓缩和DOE技术合同不得混算。阶段、评分及准入保留。

## 验收边界

原文、元数据与SHA见同名JSON。三份原PDF的六个关键页已目视核验；两类失败/重定向入口保留，搜索摘要不补成正式规格。全库扫描与四项总目标未完成。
