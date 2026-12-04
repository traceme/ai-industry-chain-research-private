# AI产业链汇报 · 图片第二版

编排日期：2026-10-22。第二版提供 **22张三栏总览＋44张手机单栏图**，是同一套内容的两种阅读方式。第一版保留在 `../brief-images-v1/`。

打开 [图片目录](index.html)，切换版本、搜索主题或卡点编号，点击后按屏幕宽度滚动阅读；可打开原图或保存PNG。`images/`适合电脑与会议，`mobile/`适合手机。每张手机版含3卡，A/B合为一张总览的6卡。缩略总览仅用于检查排版。

## 内容与变化

| 页码 | 内容 |
|---|---|
| 01—03 | 产业全景与8条关键链 |
| 04—05 | 时间线、情景与5条条件迁移 |
| 06 | Childress—微软基线、支持/否定条件、原始窗口 |
| 07 | 前道过程控制与超纯过滤 |
| 08 | 项目完成度、缺口与下一步 |
| 09—22 | 全部84项卡点，每张总览6项 |

两种版本各自完整覆盖60项档案、24项候选和393次关联公司出现；393不是去重公司数。公司名称、代码和市场改为表格；验证与反证分层显示；新增全景、基线、进展数字摘要。详见 [复核记录](REVIEW.md)。

## 证据口径

沿用第一版固定研究快照，来源提交 `a753a278cee8ca8860c9277056c8256e260b6089`。本轮为内容复核与展示优化，未重新联网取证。完整周扫仍为10-21，Childress及两项研究为10-22；各条事实保留原观察期。来源见 [SOURCES.md](SOURCES.md)。

Childress的50 IT MW是已报告接受下界，200 IT MW是合同目标，实际任务与同批现金仍未知。研究等级、颜色及公司关联不是投资评级。6个有歧义的上市地仍待核；没有在排版过程中重认定上市身份。

## 编辑、重导出与验收

完整可编辑源在仓库本目录；两个分享ZIP只包含对应图片、离线阅读器及说明。字体使用Arial/PingFang SC系统栈，参考图未提供字体元数据。不同系统字体可能影响重导出尺寸。

从仓库根执行（需要Node.js、Python 3、agent-browser及其浏览器）：

```sh
node artifacts/brief-images-v2/source/build.mjs
python3 artifacts/brief-images-v2/source/render.py
agent-browser --session brief-images-v2 close
python3 artifacts/brief-images-v2/source/package.py
```

修改样式应编辑`source/build.mjs`，`style.css`为生成文件。`deck.json`与`display-notes.json`保持第一版原样；汇报文字在`editorial.json`。渲染器逐卡核验原文、公司字段、几何边界与PNG尺寸。验收记录见`source/render-checks.json`、`source/acceptance.json`。
