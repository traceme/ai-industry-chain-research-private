# AI产业链汇报 · 图片第三版

编排：2026-10-26。沿用V2深蓝三栏版式，全面更新内容，并提供 **24张总览＋48张手机大字图**。两种版本各覆盖84项登记、60份档案、24项候选及391次公司出现（不是去重公司数）。V2原图和原ZIP保留。

网站入口：<http://172.16.22.239:4322/brief/images/>。离线打开`index.html`，点图片按屏幕宽度滚动，原图可单独保存。总览ZIP包含24张总览；手机版ZIP包含48张单栏图；完整可编辑源保存在项目目录。

## 阅读路线

| 页码 | 内容 |
|---|---|
| 01—03 | 全景、计算制造、互联与交付；区分历史披露和本次方法吸收 |
| 04—05 | 四条时间线与五条迁移假设；支持/否定和原窗口 |
| 06 | Childress原基线、E1/M1/Q1及10-25接受合同边界 |
| 07 | YieldStar 1390、Torrento X 7 nm/SPM具名产品与未知项 |
| 08 | 10-24扫描、26份当前补审、10-26方法吸收与后续顺序 |
| 09—10 | 九条SD关系及利润保留、单位任务全成本、周期/来源纪律 |
| 11—24 | 全部84项卡点速查；现行公司归属、阶段例外、补审及关系提示 |

## 内容口径

底稿取自知识库提交`7791ecdc54972674889b09b0c442450ca74f7dcc`，各文件哈希在`source/metadata.json`。编排日不是全部事实的核验日：完整扫描仍10-24，合同专题至10-25，观点吸收至10-26，历史披露保留原观察期。本次未重跑307项或重估全部公司。

九条SD均为待验证关系；C32/C37历史阶段未获确认；当前26份补审均有保留，原历史审核仍34有来源/26缺原审。Childress50 IT MW为已报告接受下界，200 IT MW是交付目标；通知、客户接受、实测任务和实收分开。颜色、研究级别与公司关联不是投资评级。见[三轮复核](REVIEW.md)、[来源](SOURCES.md)。

## 编辑与重导出

```sh
# 只有明确更新研究快照时运行；会重新固定底稿
node --experimental-strip-types artifacts/brief-images-v3/source/snapshot.mjs
# 修改editorial.json；build生成排版HTML，render逐字段核对并写图片哈希
node artifacts/brief-images-v3/source/build.mjs
python3 artifacts/brief-images-v3/source/render.py
python3 artifacts/brief-images-v3/source/package.py
agent-browser --session brief-images-v3 close
cd site && npm test && npm run build
```

`source/editorial.json`为研究正文编辑源；`source/deck.json`为84项固定快照；`source/build.mjs`含版式；`source/manifest.json`由build后render补齐尺寸与哈希。任何图片或ZIP与核验哈希不一致，网站构建会停止发布该版本。PNG、离线页与源码入Git，ZIP可复现生成，不入Git；网站构建会用Python 3自动重建两份离线包。更新快照后仍需重新内容复核，不能只换日期或执行渲染。
