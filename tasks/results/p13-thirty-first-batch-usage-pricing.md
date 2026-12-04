# P13 第三十一批：固定模型用量与计费口径

2026-10-16。第三十一批补固定模型用量、提供商档位与缓存/批量/保留容量计费；8行应取人工复核回写。累计190行（应取179、主动补核11），234项应取仍55项待审；当前48有读数/212部分/44未取/3待发布。

### 固定模型篮子：滚动窗口与付费需求分开

【事实／平台用量自述】[OpenRouter榜单](https://openrouter.ai/rankings)标明数据截至2026-10-14，本次读取2026-10-16。固定保留10月9日扫描的三个模型版本，当前滚动七天Token总量为DeepSeek V4.1 Flash 37.4T、GPT-6 Luna 7.07T、Claude Opus 5.5 5.65T；页面自带周变化为+11%、+10%、+68%。T表示万亿Token，不是金额。排名并非固定负载质量测试。

【计算】三模型合计50.12T，篮子内份额74.62%／14.11%／11.27%；不是全平台份额。旧扫描截止10月8日读数为35.6／6.57／3.83T，合计46.00T。两个快照截止日相隔六天、滚动七天区间重叠一天，因此仅记快照差：+5.06%／+7.61%／+47.52%，合计+8.96%；不能称标准周环比，也不能替代平台按其前七天计算的周变化。历史依据为signals/2026-10-09-scan-a.md及scan-b.md，原文不改。

【事实／口径】榜单计prompt与completion合计，UTC日桶；free等模型变体单列，用户或应用设为私有的请求在聚合前排除；作者Market Share按请求数，不能当Token份额。模型无free后缀不证明全部为实际付费调用。本批仍未取得输入/输出/缓存、异步批量、免费/付费数量拆分，D02-1保持部分，D02-15仅由未取改部分；两行引用同一篮子，不是两份独立证据，不能据此确认终端付费增长。

### Relace：固定提供商报价与缓存倒挂

【事实／报价】依据[公开端点文档](https://openrouter.ai/docs/api/api-reference/endpoints/list-endpoints)读取[DeepSeek端点](https://openrouter.ai/api/v1/models/deepseek/deepseek-v4.1-flash/endpoints)、[Luna端点](https://openrouter.ai/api/v1/models/openai/gpt-6-luna/endpoints)与[Opus端点](https://openrouter.ai/api/v1/models/anthropic/claude-opus-5.5/endpoints)；[字段定义](https://openrouter.ai/docs/guides/overview/models)将报价标作USD/token等单位，Token字段乘1,000,000才转为每百万Token。created是加入平台时间，不是调价生效日。2026-10-16按精确tag固定样本，均为基础端点（service_tier为空），不混用/flex或/fast。

| 模型／提供商tag | 输入 USD/百万Token | 输出 | 缓存读 | 上下文窗口 |
|---|---:|---:|---:|---:|
| DeepSeek V4.1 Flash／relace | 0.0064 | 0.80 | 0.01 | 1,048,576 |
| GPT-6 Luna／openai | 0.10 | 0.50 | 0.01 | 1,050,000 |
| Claude Opus 5.5／anthropic | 4.00 | 20.00 | 0.20 | 1,000,000 |

Relace原始name含20260910版本。浏览器Standard档显示相同提供商及三项报价；早先Jina文本丢失提供商名称且报价不同，不能把第一页最低价自动归给Relace。当前缓存读0.01高于普通输入0.0064，按原样记录，异常成因及实际路由账单未核，不擅自修正成折扣。相对10月9日固定样本输入0.016、输出1.20，仅两次挂牌快照算术差为−60%、−33.33%；量化字段当前为unknown，真实生效日、服务条件与实付未齐，不能外推同质量推理服务降价或收入下降。

### 272000：上下文加价档必须保留

Luna的基础端点另列min_prompt_tokens=272000的价格覆盖字段：输入0.20、输出0.75、缓存读0.02、缓存写0.25美元/百万Token；普通档缓存写0.125。该阈值记录API原字段，不用总窗口上限替代计费档位，也未通过真实请求核实临界点行为。Opus基础端点缓存写5、1小时写8，仍为美元/百万Token。Flex/Fast是独立服务档，不当原Standard报价变化；未拿上述挂牌价乘总流量估计平台收入。

### 直销报价：Sonnet缓存期限与Vertex输出边界

【事实／报价，访问2026-10-16，生效日未核】[研究人员官方价格](https://platform.claude.com/docs/en/about-claude/pricing)及[缓存规则](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)：固定Sonnet 4.6，研究人员 API global标准输入3、输出15、缓存读0.30、5分钟写3.75、1小时写6美元/百万Token。命中刷新有效期不额外收取刷新费，但命中Token本身仍按缓存读计费；Sonnet 4.6最低可缓存前缀1,024 Token。默认TTL五分钟，不能把两种写价当同期限的两个报价。

文档明确缓存乘数可与Batch及地域定价叠加；Sonnet 4.6 Batch输入1.50、输出7.50。inference_geo=us对输入/输出/缓存各项乘1.1，默认global为标准价；Bedrock与Google Cloud是独立地域报价，不能套直销乘数。没有实际缓存命中率、账户折扣、服务可用地区和连续同规格实付序列，D02-10/12仍部分。

[Google Cloud原Vertex价格入口](https://cloud.google.com/vertex-ai/generative-ai/pricing)本次浏览器跳转gemini-enterprise-agent-platform/generative-ai/pricing，标准表Gemini 2.5 Flash文本输出为2.50美元/百万Token，明确含response and reasoning。小于等于20万和大于20万输入Token两列同为2.50；Priority和Flex/Batch表分开，不把后者折扣价当标准输出价。实际账单、可见与隐藏思考输出拆分仍缺；独立Gemini API价格页只作交叉阅读，未混入Vertex固定样本。D02-11保持部分。

### 异步批量与保留容量：折扣不等于实际单位成本

【事实／报价规则，访问2026-10-16】[Fireworks批量文档](https://docs.fireworks.ai/guides/batch-inference)写Serverless每Token价格优惠50%，缓存命中另有50%优惠；[缓存说明](https://docs.fireworks.ai/guides/prompt-caching)又限定默认50%、具体随模型。仅在模型确实适用两项50%且实际命中的条件下，缓存输入相对普通输入价为0.5×0.5＝0.25，不能当全部请求成本降75%。专用部署缓存节省计算资源不等同相同逐Token折扣。

同一批量文档“Job expiration”列可选12/24/48/72小时，而“Handling expired jobs”仍写24小时；原文存在口径冲突，保留待核，不宣称固定完成SLA。已完成行即便整批过期仍计费并保存，失败重试成本没有从数据中消失。D02-13保持部分，需按固定模型、选择窗口及账单复核。

[AWS Provisioned Throughput规则](https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html)说明Model Units按小时收费，价格取决于模型、单元数量和承诺期限；无承诺可随时删除，1个月/6个月承诺期内不能删除，收费持续至删除。[取消与删除规则](https://docs.aws.amazon.com/us_en/bedrock/latest/userguide/prov-thru-delete.html)对Provisioned Throughput by Tokens另列取消自动续期后，当前承诺期费用仍全额收取，无论是否调用推理。两种容量产品分开记录，不把by Tokens的条款全部套到MU。

[Bedrock价格页](https://aws.amazon.com/bedrock/pricing/)的历史模型/地区示例不充当当前固定模型保留容量报价；本批未获得同模型、同区域的当前有效小时单价及真实空闲量，D02-14仍部分。不能用批量优惠50%解释保留容量利用率或推理毛利。

【复核】下一次固定相同模型与提供商，保留窗口截止日、服务档位、缓存异常和实际账单缺口。报价与平台流量是观察代理，既不能验证付费需求，也不能触发硬件卡点阶段变更。四周非缓存与付费调用序列仍不满足；其余D02性能/成本指标留待后批，不计入本次八行。
