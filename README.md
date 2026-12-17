# 登機小抄

第一次自己出國，從打包到抵達。給沒有家人或旅行團帶領的新手。

- [網站](https://sooonggg.github.io/boarding-notes/)
- [LLM Wiki](https://sooonggg.github.io/boarding-notes/wiki.html)
- [15 頁教學 HTML 簡報](https://sooonggg.github.io/boarding-notes/slides.html)
- [官方來源與逐篇 ingest 摘要](https://sooonggg.github.io/boarding-notes/sources.html)
- [流程、實際執行與反思](https://sooonggg.github.io/boarding-notes/workflow.html)
- [繳交內容整理](https://sooonggg.github.io/boarding-notes/submission.html)

## 怎麼建立

先與使用者討論，決定生活情境、受眾、語言與名稱。Codex 查閱 16 篇官方頁面，將摘要、適用範圍、段落定位與查核日期記入 `raw.json`，再整合為 `wiki.json` 的 9 個互相連結的主題。`lesson.json` 定義每頁問題及其 Wiki 事實 ID；`build.py` 依這些 ID 產生簡報與網站。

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
- `raw.json`：16 篇官方文章的 ingest 筆記，非全文鏡像。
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

## 我的旅程工具

[開啟旅程工具](https://sooonggg.github.io/boarding-notes/trip.html)：27 項分類清單、國家與機場切換、本機機票圖片／PDF 預覽、手動航班資訊、六階段步驟、地圖入口、明確點擊後的本機儲存與文字下載。支援韓國仁川、日本成田／羽田、新加坡樟宜，出發機場為桃園／松山。這是準備指引，不保證選項之間有直飛航班。

- `trip-template.txt`：工具頁 HTML 片段，由 build.py 包成 trip.html。
- `trip-data.js`：機場官方導覽入口、Wiki 提醒、清單與自編操作教學。地圖入口屬資源索引，未假稱讀取動態地圖內容。
- `trip.js`：本機互動；沒有機票上傳 API、OCR 或即時航班查詢。機票僅 Object URL 預覽，重新整理即清除。填寫欄位與進度只有按儲存才寫入 localStorage；不跨裝置同步。
- `trip-browser-check.json`：本次實際測試紀錄。原 browser-check.json 保留第一版測試當時結果。

Google Maps 僅在點擊「顯示位置地圖」後載入，使用機場名稱，不傳送旅客機票與表單。印刷與文字小抄都不包含機票檔案。

PDF 預覽使用 npm 官方套件 pdfjs-dist 4.10.38 的 pdf.mjs 與 pdf.worker.mjs，本機繪製、不上傳原檔；授權見 PDFJS-LICENSE.txt。選擇 PDF 後才載入模組。受密碼保護或不支援檔案會提示改用圖片。

## 期末專案修改（2026-12-17）
- `project.html`：專案目的、功能、AI 協作方式與限制。
- `final-check.json`：本次實際測試紀錄，與原始 Wiki 作業紀錄分開。
- 旅程條件變更後保留原有欄位，標示待核對，重設受影響的清單勾選。
- 手動確認不代表航空公司驗證；未填欄位仍顯示待確認。
- 底部固定儲存工具列；手機單欄選單；平板首頁避免卡片擠壓。
- 2026-12-17 重核 S03、S06、S07 行動電源相關段落；其餘來源保留原查核日期。
