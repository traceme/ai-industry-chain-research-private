# 证券市场口径修复：保留交易所语境，不以代码形状认定市场

复核与修复：2026-10-23，起点`adedb53`。范围为市场解析、标的聚合与展示；不改变账户准入决定、研究阶段或历史图片。

## 原因与修复

已先运行真实知识库回归，复现C32的XFAB/SOI及C51/C54/C55/C58相关欧洲载体被档案、演示标为美国。问题有两层：`inferMarkets`拆出代码后丢掉交易所语境；裸字母代码又默认归美国。标的页另读交易所，因而同源数据出现分歧。检查中还发现TASE可被当成代码，以及Nasdaq北欧名称需与美国Nasdaq分开。

修复后优先使用明确后缀和原单元格交易所；缺市场证据的裸代码保留未填。交易所名称不作为代码。标的合并中，已有明确证券载体时，无市场的重复提及不凭空生成第三条证券；原档来源继续保留。同代码跨市场的真实载体仍分列，例如ASML两地与CAMT两地。OTC/台湾本地/范围外的原准入规则不放宽。

## 载体核验

下表为本轮读取的发行人或交易所身份资料，不使用行情变动判断市场；网页未标发布日期者以2026-10-23为访问日。

| 实体 | 本地代码／市场 | 原始来源 |
|---|---|---|
| X-FAB | XFAB／Euronext Paris | [发行人投资者页](https://www.xfab.com/investors) |
| Soitec | SOI／Euronext Paris | [发行人证券资料](https://www.soitec.com/fr/home/investisseurs/actionnaires---analystes/action---analyse-financiere) |
| ABB | ABBN／SIX；ABB／Nasdaq Stockholm另列，不能当美国Nasdaq | [发行人上市资料](https://global.abb/group/en/investors/investor-and-shareholder-resources/share-listing)；ABBNY为另一个OTC载体 |
| Siemens | SIE／Xetra；SIEGY另列 | [发行人基本资料](https://www.siemens.com/de-de/company/investor-relations/share-bonds-rating/basic-data-key-share-figures/) |
| Prysmian | PRY／意大利交易所 | [交易所证券资料](https://www.borsaitaliana.it/borsa/azioni/listino-ufficiale.html?isin=IT0004176001&lang=en&mic=MTAA) |
| Siemens Energy | ENR／Xetra | [交易所证券资料](https://live.deutsche-boerse.com/equity/siemens-energy-ag?mic=XETR) |

并未因此重新确认委托人账户的OTC权限，也不将所有外国公司在美国的载体都视作同种证券。

## 验证与影响

新增`site/tests/market-context.test.mjs`覆盖七个真实档案行在档案、演示、标的中的一致性，以及未知代码、中文交易所、北欧、TASE、双市场和分号分隔载体边界；同一格的欧洲代码不借用另一代码的OTC语境。原先依赖“TEST没有市场也算美国”的测试改为显式NYSE，另保留未知代码断言。

实际重算仍为292公司条目、默认美国筛选138；不是依据旧数硬凑结果。V1/V2、原始研究阶段与P14模型保留。图卡中的“上市地待核”属于冻结版本的保守展示；未来重导出应从修复后的知识库生成新快照，不追改旧图。

本轮最终测试、构建、浏览器和保护项记录见`tasks/results/earnings-market-2026-10-23-acceptance.json`。
