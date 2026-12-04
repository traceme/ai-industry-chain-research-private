# P13 第三十批：模型资源承诺与合同取消权

2026-10-16。第三十批补模型资源承诺、Colossus合同终止权、融资去重及Abilene相邻园区边界；4行应取人工复核回写。累计182行（应取171、主动补核11），234项应取仍63项待审；当前48有读数/211部分/45未取/3待发布。

### Colossus：取消条款改变合同覆盖解释

【事实／合同】[SpaceX 424(b)(4)招股书（2026-06-11，印刷147页）](https://www.sec.gov/Archives/edgar/data/1181412/000162828026042639/spaceexplorationtechnologi.htm)披露，2026年5月与Anthropic签署的协议涉及Colossus与Colossus II约325,000块NVIDIA GPU，约定每月12.5亿美元至2029年5月，2026年5、6月爬坡期费用较低。关键限制是初始三个月后，任一方均可提前90天通知终止。不能把月费乘剩余月份当不可取消收入或已回款；未取得后续实际账单、付款和是否行使终止权的记录。

【事实／口径】同书印刷90—91页将Nameplate Compute Draw定义为期末已安装GPU数乘相应功耗，2026年3月31日为1.0GW；明确不代表实际耗电或利用率，并排除冷却、配电损耗等设施负载。不得与电网进线、发电装机直接相加或相除求利用率。

【事实／范围】[Anthropic 5月6日公告](https://www.anthropic.com/news/higher-limits-spacex)与[供应方同日公告](https://x.ai/news/anthropic-compute-partnership)是Colossus1超过220,000块GPU、客户称超过300MW及当月可用的较早口径；6月招股书覆盖两座园区。两期容量不能相加，325,000减220,000也不能作为净新增GPU：覆盖范围、日期及“超过/约”限定不同。交付账本中的Colossus1原站仍缺单站费用及验收记录，联合合同取消条款不擅自分摊到单站。

### Anthropic：Series H与采购承诺不能重复累计

【事实／融资公告】[5月28日Series H公告](https://www.anthropic.com/news/series-h)称融资650亿美元，其中包含此前已承诺的150亿美元云厂商投资，并明确包括Amazon的50亿美元。【计算】650−150＝500亿美元只是本轮总额扣已承诺部分的算术余项，不是本批核实的净现金到账；不能再将Amazon 50亿美元加至650亿美元。

【事实／合同与计划】[4月20日AWS协议](https://www.anthropic.com/news/anthropic-amazon-compute)承诺未来十年采购超过1,000亿美元，容量上限5GW，接近1GW预计2026年底上线；文中称当时已用超过100万Trainium2芯片，但不公开新增合同逐站验收MW。Amazon当日投资50亿美元、未来最多追加200亿美元分别列示，未来追加不是已实缴现金。

[4月6日Google/Broadcom公告](https://www.anthropic.com/news/google-broadcom-partnership-compute)只写多GW、预计2027年开始；[5月28日后续公告](https://www.anthropic.com/news/series-h)具体写5GW，并提及Colossus1和2协议。属于承诺范围补充，不是截至本日5GW已交付。

【事实／计划】[AMD 7月22日公告](https://ir.amd.com/news-events/press-releases/detail/1292/amd-and-anthropic-announce-strategic-partnership-to-deploy-up-to-2-gigawatts-of-amd-instinct-mi450-series-gpus)另列MI450系列上限2GW、首个1GW于2027上半年开始部署，以及未来最高50亿美元股权投资。部署、投资均未到实际兑现期；不把GPU采购、云容量和工程项目视为互斥资产后简单加总。自建/租用实际支出、当前可用容量和付款仍缺，D01-8保持部分。

### Abilene：既有园区与微软相邻新园区分开

【事实／计划与实绩自述】[Crusoe 2026-03-27公告](https://www.crusoe.ai/resources/newsroom/crusoe-announces-new-900-mw-ai-factory-campus-in-abilene-texas-to-support-microsoft-ai-infrastructure)区分既有园区与为Microsoft建设的相邻新园区。既有首期两栋各100MW已通电，后续六栋计划将园区扩至1.2GW并于2026年底完工。相邻新园区为900MW规划口径，含900MW现场发电，两栋各336MW关键IT负载，首栋预计2027年中通电；清地与场地准备已开始。336×2＝672MW为设计IT负载，不能将900MW称为已验收IT算力；1.2＋0.9＝2.1GW是公告的全场地规划总量，不是OpenAI已投运量。

【事实／历史合同】[OpenAI 2025-07-22公告](https://openai.com/index/stargate-advances-with-partnership-with-oracle/)的4.5GW是新增开发协议；[9月23日五站公告（10月22日补地点）](https://openai.com/index/five-new-stargate-sites/)把五站、Abilene及CoreWeave列入接近7GW计划，并列当时潜在相邻扩张600MW。这个历史设想不能当作当前已交付。Crusoe新公告没有给出600MW旧设想与900MW新园区逐项对应，故不推算二者差额，也不据此宣称整个Stargate取消。

[OpenAI 2026-04-29更新](https://openai.com/index/building-the-compute-infrastructure-for-the-intelligence-age/)称已超过锁定10GW目标，并称Abilene使用OCI/GB200完成模型训练。这能支持已有训练运行，不能证明全部锁定容量已投运。逐项目现金支出、净新增合格MW及全组合去重仍缺；D01-6与D01-10保持部分。

### xAI融资与主体边界

【事实／融资公告】[2026-01-06 Series E公告](https://x.ai/news/series-e)称完成200亿美元融资，并称2025年末Colossus I/II超过100万H100等效GPU；等效算力不能直接当物理GPU台数。[2月2日公告](https://x.ai/news/xai-joins-spacex)确认SpaceX收购xAI；本批因此把xAI作为历史主体与集团AI业务分列，不沿用“独立非上市主体”来解释集团现金。没有把集团融资或业务覆盖率分摊给Colossus单站，也不改变账户准入。

【判断／范围】本批核对三家公司新闻入口的可见条目及定向检索，未取得全组合逐站最新验收/付款序列；入口没有出现目标字段不等于本周没有变化。OpenAI模型发布页已读取但未出现检索线索所称训练GPU数，本批不采用该数字。上述四条均保持部分读数，原始读数日期保留，不把10月16日访问当作新增实绩。

复核重点：取得Colossus后续账单/收款及取消权是否行使；核对AWS已到期爬坡容量的验收；按站点和合同键核对剩余Stargate项目；融资、采购与供应商投入沿同一交易链去重。无法判断的条件继续记未知，不据合同额度改变阶段或重点跟踪方向。
