# C49：Santa Clara同合同接受、变更与回款接续

核验日：2026-11-08。按[11-07排序](2026-11-07-project-review-and-next-priorities.md)首先完成客户侧定向查新。本轮有清单审批状态与集团初步财报补证，未取得新增同合同接受或实收。阶段、评级与估值结论不变。

## 固定对象与证据边界

主对象是Santa Clara / Silicon Valley Power → HD Hyundai Electric America的主变采购；制造商→美国销售公司的上游合同另列，National Grid合同独立。沿用[第104批](../tasks/results/p13-104th-batch-hd-customer.json)及[第105批](../tasks/results/p13-105th-batch-hd-delivery.json)原件定位：2024-02-16三张发票为同日首里程碑合计6,064,342.40美元，不是三个回款期；客户合同60,643,424美元、上游48,046,195.5美元不能相加或将差额当利润。7台115/60kV与2台230/115kV基础采购、3台选择权分列，不合并成已验收数量。

| 链条字段 | 原基线／本轮补核 | 当前判断与重开条件 |
|---|---|---|
| 制造、运输、现场接受 | 原2026-07-27客户声明：至少一台115/60kV、336MVA抵Stockton港，客户见证FAT。本轮工程入口检索未取得同台现场接受文件 | 到港和FAT不等现场验收；需序列号/站址、SAT或客户接受日及留款释放条件 |
| 已签日期／费用变更 | 沿用2026-07-31纠正公告：客户要求延长，变更未签、新终点未填。DART该公告的可见版本链仍列07-31和原2023-12-01 | 只描述该链接版本链，不宣称全市场无修订；需双签正文、生效日、日期/金额/责任变化，保留原节点 |
| 后续付款 | 26-985覆盖08-15至09-18；本轮首次接续其10-20通过记录 | 审批是行政事件，不新增HDHEA现金。原附件URL与旧批次相同，未重读旧32份PDF/476页OCR |
| 06-06覆盖缺口 | 26-662标题止于06-05；26-793始于06-07 | 缺口仍在，不能写当日零付款；待更正清单或该日明细出现 |
| 09-18以后 | City Bills按议程日期倒序取最新10项，最新仍26-985 | 仅所取列表无更晚市级清单；不等无付款。26-1087为Stadium Authority九月账单，不归SVP |
| National Grid第二合同 | 原九台400/275kV，三报告累计收款序列沿用 | 本轮只取得集团Q3初步业绩，未取得该合同9M附注；不拼接Santa Clara，也不外推收款 |

来源：[26-985历史动作API](https://webapi.legistar.com/v1/santaclara/matters/26852/histories)、[原清单附件入口](https://webapi.legistar.com/v1/santaclara/matters/26852/attachments)、[26-662](https://webapi.legistar.com/v1/santaclara/matters?%24filter=MatterFile%20eq%20%2726-662%27)、[26-793](https://webapi.legistar.com/v1/santaclara/matters?%24filter=MatterFile%20eq%20%2726-793%27)、[最新City Bills查询](https://webapi.legistar.com/v1/santaclara/matters?%24filter=substringof%28%27City%20Bills%27%2CMatterTitle%29&%24orderby=MatterAgendaDate%20desc&%24top=10)、[DART既有合同版本入口](https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260731801146)。均本轮取得；事件日期保持各自原期。

## 新取得的财报能说明什么

【初步实绩／发行人自报】HD Hyundai Electric（267260，KRX）[10-27 DART合并初步业绩正文](https://dart.fss.or.kr/report/viewer.do?rcpNo=20261027800226&dcmNo=11628312&eleId=0&offset=0&length=0&dtd=HTML)：2026Q3收入11,799、营业利润2,845，单位均为**亿韩元**；公告注明外部审阅尚未完成、可修订。[IR目录](https://www.hd-hyundaielectric.com/elect/en/IR/IRdata1.jsp)列出同日3Q材料。取得日11-08，不算11月实绩。

【推断】新增集团盈利背景，但不能确认大型主变同规格净价、Santa Clara接受/现金或National Grid收款。初步盈利表没有现金流和上述合同附注；不关闭产品现金缺口，不更新P14条件估值或按峰值利润判定便宜。尚未取得完整新季度附注，不写未经发行人确认的发布日期。

## 获取失败与停止条件

原2023采购议案21747仅列POST MEETING MATERIAL附件。本轮直取在55秒超时，只到约1.88MB／预期约3.07MB，PDF解析失败；Jina仅返回页数元数据且正文空。两种结果均不采用正文，不能据此判断签署状态，也未声称目视核验。证据与请求范围保存在[归档清单](../sources/archive/2026-11-08-priority/manifest.json)。API按标题检索和搜索引擎均非穷尽检索。

本轮有界取证完成，核心闭环未完成。仅在新市级付款清单、06-06补档、同台SAT/接受、双签修订或National Grid新季度合同附注出现时重开；未发布前不重复旧附件与OCR。
