// 快照日期 2026-10-10，复盘后允许整体更新
// R5 数据新增 C84 后为 84 个登记编号；S3 是登记假设，不进入已核验轮动卡。
// 代表严格使用既有 usTickers；targets 另识别准入格中明确列出的 ADR。
// P5 构建日 2026-10-10：候选供需段不计入高亮，其他精确值经视图核对。
import test from 'node:test';
import assert from 'node:assert/strict';
import { loadKnowledgeBase } from '../src/lib/load.ts';
import { mapLevels, highlightRow, rotationCards } from '../src/lib/views.ts';
const kb = loadKnowledgeBase();
test('T8 快照：七格计数', () => {
  assert.deepEqual(mapLevels(kb).map((l) => ({ id: l.id, ...l.counts })), [
  {
    "id": 0,
    "dossier": 0,
    "register": 0,
    "current": 0,
    "upcoming": 0,
    "companies": 0
  },
  {
    "id": 1,
    "dossier": 5,
    "register": 7,
    "current": 2,
    "upcoming": 0,
    "companies": 6
  },
  {
    "id": 2,
    "dossier": 10,
    "register": 13,
    "current": 5,
    "upcoming": 0,
    "companies": 2
  },
  {
    "id": 3,
    "dossier": 11,
    "register": 12,
    "current": 6,
    "upcoming": 0,
    "companies": 3
  },
  {
    "id": 4,
    "dossier": 19,
    "register": 25,
    "current": 6,
    "upcoming": 7,
    "companies": 10
  },
  {
    "id": 5,
    "dossier": 13,
    "register": 15,
    "current": 3,
    "upcoming": 4,
    "companies": 6
  },
  {
    "id": 6,
    "dossier": 1,
    "register": 1,
    "current": 0,
    "upcoming": 0,
    "companies": 0
  }
]);
});
test('T8 快照：各级代表与无美股回退', () => {
  assert.deepEqual(mapLevels(kb).map((l) => ({ id: l.id, tickers: l.leads.tickers.map((t) => t.ticker), fallback: l.leads.fallback?.ticker ?? null })), [
  {
    "id": 0,
    "tickers": [],
    "fallback": null
  },
  {
    "id": 1,
    "tickers": [
      "NVDA",
      "AMD"
    ],
    "fallback": null
  },
  {
    "id": 2,
    "tickers": [
      "MU",
      "TSM"
    ],
    "fallback": null
  },
  {
    "id": 3,
    "tickers": [
      "ANET",
      "AAOI"
    ],
    "fallback": null
  },
  {
    "id": 4,
    "tickers": [
      "TLN",
      "ETN"
    ],
    "fallback": null
  },
  {
    "id": 5,
    "tickers": [
      "AEHR",
      "ASML"
    ],
    "fallback": null
  },
  {
    "id": 6,
    "tickers": [],
    "fallback": null
  }
]);
});
test('T8 快照：高亮集合', () => {
  assert.deepEqual(kb.entries.filter(highlightRow).map((e) => e.id).sort(), [
  "C01",
  "C05",
  "C13",
  "C16",
  "C19",
  "C25",
  "C35",
  "C38",
  "C48",
  "C52",
  "C84"
]);
});
test('T8 快照：五卡成员 ID 与顺序', () => {
  assert.deepEqual(rotationCards(kb).map((c) => ({ label: c.label, ids: c.members.map((e) => e.id) })), [
  {
    "label": "缓解中",
    "ids": []
  },
  {
    "label": "共识顶",
    "ids": [
      "C06",
      "C12",
      "C13",
      "C19",
      "C25",
      "C30",
      "C31",
      "C32",
      "C38",
      "C39"
    ]
  },
  {
    "label": "确认中",
    "ids": [
      "C01",
      "C03",
      "C05",
      "C83",
      "C16",
      "C35",
      "C45",
      "C48",
      "C49",
      "C52",
      "C54",
      "C57"
    ]
  },
  {
    "label": "接下来",
    "ids": [
      "C26",
      "C65",
      "C18",
      "C21",
      "C28",
      "C44",
      "C50",
      "C53",
      "C58",
      "C60",
      "C61",
      "C77"
    ]
  },
  {
    "label": "候选",
    "ids": [
      "C04",
      "C14",
      "C62",
      "C72",
      "C74",
      "C75",
      "C79",
      "C80",
      "C81"
    ]
  }
]);
});
