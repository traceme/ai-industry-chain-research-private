# AI产业链研究 · V5精简汇报

2026-10-27编排。**22张总览＋44张手机图**：8张正文、14张卡点速查。正文从V4的12页收敛为8页，主要保留结论、证据、反证及下一步。

在线阅读：<http://172.16.22.239:4322/brief/images/>。离线包解压后打开`index.html`。26张V4历史版保留在网站`/brief/images/v4/`。

## 阅读顺序

| 页 | 内容 |
|---|---|
| 01 | 全景、目标与证据边界 |
| 02 | GPU/ASIC、制造、材料与隐蔽约束 |
| 03 | 光、电、散热、融资与订单质量 |
| 04 | 四条时间线、利润现金与市场预期 |
| 05 | 五条条件迁移路径 |
| 06 | Childress同批交付与原窗口 |
| 07 | YieldStar 1390、Torrento X/SPM过滤 |
| 08 | 当前进度与五项优先工作 |
| 09—22 | 全部84项登记及391次公司关联 |

## 证据与维护

[REPORT-MAP](REPORT-MAP.md)列主题和边界；[REVIEW](REVIEW.md)列复核范围；[SOURCES](SOURCES.md)保留原件入口。完整扫描仍10-24，知识库快照10-26；重编不刷新阶段、估值或原观察窗口。

正文：`source/editorial.json`；附录：`source/deck.json`。Node 22.12+、Python 3与agent-browser用于重建：

```sh
node artifacts/brief-images-v5/source/build.mjs
python3 artifacts/brief-images-v5/source/render.py
python3 artifacts/brief-images-v5/source/package.py
cd site && npm test && npm run build
```

HTML变更后须重新渲染，未经尺寸与哈希核验不发布。ZIP由构建生成，不入Git。
