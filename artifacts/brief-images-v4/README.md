# AI产业链研究 · 项目全局图片汇报

2026-10-27重编，V4项目版。**26张三栏总览＋52张手机图**，覆盖项目目标、产业机制、研究证据、进度及下一步；12页正文与14页卡点速查组成完整汇报。

在线入口：<http://172.16.22.239:4322/brief/images/>。两个ZIP分别提供总览和手机图，解压后打开`index.html`，点图进入阅读。V2/V3历史产物保留。

## 阅读顺序

| 页码 | 研究内容 |
|---|---|
| 01 | 项目目标、17层全景、四问与证据进度 |
| 02 | 融资、合同、客户信用与收益分配 |
| 03—04 | 材料、HBM、厂务、设备零件；光学与现场供电替代 |
| 05—07 | 利润现金、GPU/ASIC竞争、企业需求与三层回报 |
| 08—09 | 四条时间线、五条条件迁移路径 |
| 10—11 | Childress同批交付；1390/SPM产品证据 |
| 12 | 已完成、尚缺证据与五项优先工作 |
| 13—26 | 全部84项登记、60份档案、24项候选、391次公司关联 |

## 证据口径

[REPORT-MAP](REPORT-MAP.md)定位研究主题、图卡与证据边界；[REVIEW](REVIEW.md)说明复核范围；[SOURCES](SOURCES.md)保留来源及日期。10-27是编排日，完整扫描仍10-24，知识库快照为10-26；不据改写刷新事实日期、阶段或估值。九条SD关系仍需验证，Childress原窗口保留。

## 维护

正文在`source/editorial.json`；附录固定快照在`source/deck.json`。重新生成HTML后必须渲染、核对再发布。网站构建自动打包，ZIP不入Git。Python 3与Node 22.12+为维护环境。

```sh
node artifacts/brief-images-v4/source/build.mjs
python3 artifacts/brief-images-v4/source/render.py
python3 artifacts/brief-images-v4/source/package.py
cd site && npm test && npm run build
```
