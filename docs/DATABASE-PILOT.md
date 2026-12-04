# 结构化研究数据与 SQLite 查询层试点

## 11-08当前增量

131输入、81资产、75观察；新增六项结构化资产及三条登记（10-20清单审批、10-27集团Q3初步收入/营业利润）。原72条、三轮921审核/389处置版本和冻结协议保持；11-07截止查询仍72条，完整扫描仍11-04。原件见`sources/archive/2026-11-08-priority/manifest.json`，观察见`research_data/observations-2026-11-08.json`；目录与失败文件仅记录查新范围，不算新增实绩。下文是历史增量记录。

## 11-07当前增量

输入129份，新增13项正文抽取资产及19条登记观察，总75资产/72观察。包含同季财务重读、管理层转录、指引和未知；旧53条观察及三轮921审核、389文本版本不回填。11-07登记前查询应仅53条，完整扫描仍11-04；H2/H3工程与H4计划不能写入冻结协议接受字段。清单：`sources/archive/2026-11-07-priority/manifest.json`，事件：`research_data/observations-2026-11-07.json`。下文为历史范围。

## 11-06定向事件增量（当前范围）

输入清单127份，新增归档清单与事件文件各一；保留原125项内容及哈希。归档资产45→62、独立登记观察32→53；三轮307指标/921审核/389处置版本、两版Childress协议和26份版本审核不变。新记录分实绩、指引、当前说明与未知，17项归档含3份原XLS及正文抽取，不等17份独立来源。

事件文件`research_data/observations-2026-11-06.json`与归档`sources/archive/2026-11-06-priority/manifest.json`保留事件期、发布、取得/登记时间。本轮登记前的as-of查询应仍仅32条；历史AMD声明不倒填旧扫描，集团融资不填批次接受。旧冻结协议保持NULL与原窗。

修复只读SQLite连接：显式`uri=True`，避免不同SQLite编译默认值导致“unable to open database file”；路径特殊字符、缺失文件不创建、SQL guard关闭后仍禁止写入均纳入回归。数据库是可重建派生层，旧扫描和研究正文仍为真值。以下11-04及更早章节为历史范围。

## 11-04真实增量与当前用法

当前输入清单为125份文本文件，另核验45项归档资产的字节哈希；覆盖三轮扫描（10-21、10-24、11-04）、921条逐项审核、389个处置文本版本、32条独立观察记录。11-03的两轮基线清单和扫描账本另存为`research_data/pilot-baseline-2026-11-03.json`、`scan-list-baseline-2026-11-03.md`，供历史回归测试使用。以下编号章节描述11-03初版，范围以本节为准。

新增`source_assets`关联原始URL、取得时间、发布日期、持久路径和SHA-256；`observations`关联指标/主体、事件期、数值/单位、主张性质、原件位置与登记时点。45项包括PDF原件、正文抽取和衍生文本，不是45个独立来源；32条记录也不是32份独立客户确认。已归档材料见`sources/archive/2026-11-04-weekly/manifest.json`，58组查询原始输出单独保留，失败查询不当取得原件。

```sh
python3 tasks/research_db.py build
python3 tasks/research_db.py verify
python3 tasks/research_db.py diff --from 2026-10-24 --to 2026-11-04
python3 tasks/research_db.py observations --subject MH02-CH01/H4
python3 tasks/research_db.py observations --as-of 2026-11-03T23:59:59Z
python3 -m unittest discover -s tasks -p 'test_research*.py'
```

`observations --as-of`按本项目登记时间筛选，必须带时区；取得/登记时间不是公开市场最早获知时间。事件期可能仅能定位季度，缺失发布日期保持NULL。外观风险推断与接受/现金未知分行记录，未知值为NULL；不得把后来的观察写进Childress v1/v1.1。指标历史查询仍按扫描快照工作，两种时点不混用。

11-04相对10-24的处置差异和声明更新均为43项；状态21有读数、249部分、37未取。已有10-21至10-24的39项文本差异/20项源声明保持。归档字节漂移将拒绝默认查询及重建；失败构建保留原库。`cache-audit`对相对路径按仓库根目录解析，历史绝对临时路径仍按原路径检查。

30项测试覆盖原有23项及7项增量/归档/历史隔离检查，包含同一秒内的小数时间边界；网站仍由Markdown构建，不接数据库运行时。26份审核均有保留，技术测试不改变其研究结论。

历史初版日期：2026-11-03。决定：经委托人同意，先做可重建查询层，保留研究正文、原始记录与静态网站。数据库不是第二个可编辑真值，不新增产业事实、不升级阶段或审核结论。

## 1. 范围与权威来源

- 307项指标定义：`tasks/results/p13-scan-inventory.json`；这是既有定义快照，不覆盖后续扫描行内的指标措辞。
- 两轮完整扫描：`weekly-2026-10-21-row-review.json`和`weekly-2026-10-24-row-review.json`，合计614条审核；每轮指标措辞、频率、处置、日期与原始JSON分别保留。
- Childress：`research-2026-10-22-childress-protocol-v1.json`和`-v1-1.json`；对应Markdown保留为解释与取证规范。
- 26份版本审核：`current-audit-2026-10-24-priority.json`、具名审核原文与对应档案，当前索引作为固定输入留存。
- 62份权威输入路径及SHA-256固定在`research_data/pilot.json`。部分文件只作溯源附件保存，不代表其全部内容已结构化。

不导入全部948份历史JSON，不迁移长篇研究，不新增网站API，不将临时抓取成功当作证据通过。当前全库扫描仍为10月24日；本次数据库构建时间不是数据更新日期。

## 2. 存储约定

`research_data/schema.sql`定义表结构；`tasks/research_db.py`只使用Python标准库构建和查询。推荐沿用项目现有Python 3.10或更新环境。数据库位于`var/research/pilot.sqlite3`，已加入Git忽略，可删除重建。

| 表 | 职责与边界 |
|---|---|
| input_files / metadata | 原始文本、SHA-256、输入清单、结构版本和导入程序哈希；不以文件修改日推测产业日期 |
| indicators | 指标ID、规范化CID与原定义JSON；如C43的说明后缀仍保留在原文 |
| scan_runs / scan_reviews | 一轮扫描及逐项复核；以日期+指标ID唯一定位；保留源文件changed，不自动重判 |
| reading_versions | 指标处置的文本版本；相同指标、文本、原日期和状态去重。不是把一句多指标叙述强行拆为数值观测 |
| sources / source_links / fetch_attempts | URL级去重、原始位置、用途、抓取记录。链接数不是独立来源数；读取成功不是验证成功 |
| protocols / tranches / protocol_tests | 两个冻结协议版本、每版四批、E1/M1/Q1；原窗、下界与未知值分开 |
| audits | 审核文件、审核覆盖的档案哈希、导入版本哈希、范围与原文结论；哈希匹配不等于无保留通过 |

所有导入记录可回到原文件与JSON位置。原JSON完整留存，便于检查未展开字段。数字只结构化现有协议明确给出的字段，不从散文猜测净价、单位或观测日。

## 3. 使用命令

从仓库根目录运行，输出为可管道处理的JSON：

```sh
# 构建、校验、概览
python3 tasks/research_db.py build
python3 tasks/research_db.py verify
python3 tasks/research_db.py summary

# 查询指标与历史；as-of按已导入扫描日期回看
python3 tasks/research_db.py indicator C03-3
python3 tasks/research_db.py history C03-3
python3 tasks/research_db.py indicator C03-3 --as-of 2026-10-22
python3 tasks/research_db.py diff --from 2026-10-21 --to 2026-10-24

# 按协议登记/修订时点回看；必须含时区
python3 tasks/research_db.py childress
python3 tasks/research_db.py childress --version v1
python3 tasks/research_db.py childress --as-of 2026-10-22T02:05:00Z

# 来源关联、审核版本、原临时缓存状态
python3 tasks/research_db.py sources --indicator C03-3
python3 tasks/research_db.py audits
python3 tasks/research_db.py cache-audit

# 指定另一个派生文件；全局参数置于子命令前
python3 tasks/research_db.py --db /tmp/research-pilot.sqlite3 build
python3 -m unittest discover -s tasks -p 'test_research_db.py' -v
```

查询连接为只读。导入前核对固定输入哈希，在临时数据库中事务写入，完成完整性、外键及原文回读校验后原子替换输出。异常不覆盖原库，也不覆盖无关文件/其他用途数据库。

输入、清单、结构或程序变化时，查询默认拒绝使用旧库。确需检查旧快照，可加全局参数`--allow-stale`，输出仍明确列出`inputDrift`。这不授予旧审核对当前工作树的适用性。`audits.matches_imported_version`只回答数据库内的导入版本是否匹配原审。

## 4. 不可混淆的口径

1. **审核时间与观察时间**：读数日期保留`observation_date_raw`，不把10月24日复核变成10月24日实绩。`first_imported_scan`仅是试点内首次见到该文本的扫描，不是事实首次公布日。
2. **历史查询边界**：指标as-of只覆盖已导入扫描快照，没有扫描前的完整信息集；协议as-of依据已有`registeredAtUtc`/`amendedAtUtc`，不能倒填登记前的基线。
3. **变化计数**：两轮文本、日期或状态对比为39项差异；10月24日源记录声明20项更新，比较基准与更新定义不同。两者同时展示，不将39写成产业新读数。
4. **下界与未知**：50 IT MW是已报告接受下界，精确当前总量为NULL；200是合同目标。H2—4接受状态和接受量未知，NULL不作0。8条批次记录是2版本×4批，不是8个项目。
5. **事件与因果**：客户接受精确日未取得，仅保留H1事件月份和公告日；E1、M1、Q1分别记录，不自动判分或因机器日期改变状态。
6. **同源与独立性**：三份Childress资料按原约定标记同一发行人IREN，仍是不同文件；不标记为同一原始文档，也不当三份独立客户确认。其他URL默认`unassessed`，不按域名猜独立性。
7. **原件与缓存**：`cache-audit`只检查记录中的原路径及预期哈希，报告缺失/匹配/不匹配。不存在的临时路径不被自动修补，不声称其他位置没有副本；后续持久归档另立任务。
8. **当前与历史审核**：数据库记录保留26份有保留意见；现行构建通过不改变研究审核状态、原窗口或P14冻结要求。

## 5. 后续更新与退出

先创建新的受版本控制原始记录，再显式扩充`pilot.json`的输入列表、扫描列表与哈希。审核输入差异后运行测试和build；不要自动刷新全部哈希以绕过漂移提示。每轮扫描必须完整、无重复覆盖307项；若研究范围本身改变，另行升级清单和验收，不悄悄改变计数。

Childress当前导入器刻意只支持已审定冻结协议。未来接受、现金或迟到证据应增加独立事件记录和相应测试，不修改v1/v1.1或把后来的事实回填进旧版；扩展前须明确观察时点、获知时点、原件及版本关系。尚未实现任意数值时间序列、自动独立性判断和网站接库。

验收要求：原文回读相等、307项无遗漏、未知与原窗保留、修订前查询看不到修订后内容、外键/唯一键有效、旧输入漂移可识别、失败构建保留旧库、删除后重建逻辑哈希一致、来源与审核可追溯。单纯“SQLite integrity_check通过”不替代这些检查。

退出试点只需停止使用查询命令，权威研究文件与网站仍可独立工作。派生数据库不必提交Git；恢复依赖已跟踪输入、结构和导入程序。未来若数据库承担唯一写入，必须另行设计备份恢复、审计与可读导出，不能沿用“随时删除”的约定。
