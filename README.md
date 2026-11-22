# 登機小抄

第一次自己出國，從打包到抵達。給沒有家人或旅行團帶領的新手。

- [網站](https://sooonggg.github.io/boarding-notes/)
- [LLM Wiki](https://sooonggg.github.io/boarding-notes/wiki.html)
- [15 頁教學 HTML 簡報](https://sooonggg.github.io/boarding-notes/slides.html)
- [官方來源與逐篇 ingest 摘要](https://sooonggg.github.io/boarding-notes/sources.html)
- [流程、實際執行與反思](https://sooonggg.github.io/boarding-notes/workflow.html)
- [繳交內容整理](https://sooonggg.github.io/boarding-notes/submission.html)

## 怎麼建立

先與使用者討論，決定生活情境、受眾、語言與名稱。Codex 查閱 14 篇官方頁面，將摘要、適用範圍、段落定位與查核日期記入 `raw.json`，再整合為 `wiki.json` 的 8 個互相連結的主題。`lesson.json` 定義每頁問題及其 Wiki 事實 ID；`build.py` 依這些 ID 產生簡報與網站。

這是由 LLM 協助整理的 Wiki 與可追溯的生成流程，網站本身是靜態 HTML，不包含即時 LLM 聊天或自動交通查詢。所有英文求助句與示意登機證為 AI 編寫的教學內容。

## 重建

Python 3，僅使用標準函式庫：

```sh
python3 build.py
python3 check.py
python3 -m http.server 8766
```

使用瀏覽器開啟 `http://localhost:8766/`。亦可直接開啟 HTML；無外部字型或套件依賴。

## 原始資料與規則

- `AGENTS.md`：之後新增主題應遵守的開發、引用與查核規則。
- `raw.json`：14 篇官方文章的 ingest 筆記，非全文鏡像。
- `wiki.json`：主題、事實、來源 ID、英文練習及相關條目。
- `lesson.json`：教學大綱與檢索問題。
- `workflow.json`：先討論後生成的決策、回圈與實際來源問題。
- `run-log.json`：這次生成的每頁查詢、Wiki、事實與來源對照。
- `checks.json` / `browser-check.json`：程式與實際瀏覽器檢查紀錄。
- `seed.py`：首次建立資料的腳本；後續以 JSON 為準，勿重跑覆蓋人工修正。

## 使用範圍

中文為主，長榮航空為主要案例，韓國只是目的地練習；比較案例含華航及大韓航空。資料查核日為 **2026-11-22**，出發前仍須核對當次官方規定。無個人入境資格保證、無即時航班或票價、無 API key 或旅客個資。

## AI 協作

使用者決定主題、受眾、語言、案例及名稱；Codex 協助資料查詢、知識整理、程式、視覺與測試。反思記錄的是此次資料處理觀察，不冒充使用者的旅行經驗。
