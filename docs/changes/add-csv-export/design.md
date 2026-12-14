# Design・add-csv-export

## Context
Flask＋SQLite；session role（officer/guest）；models.query_appointments 已支援 category 篩選。

## Goals
導出與當前篩選一致；權限正確；Excel 兼容（BOM）；可測試。

## Decisions
- 權限：复用 models.is_officer(session)；guest → 403（abort）。
- 導出內容：query_appointments(category, sort, per_page=large) 全量當前篩選結果（不分頁）。
- CSV：csv.writer＋表頭 id,category,title,date,status；前置 "\ufeff" BOM；mimetype text/csv＋Content-Disposition attachment。
- 前端：index.html 僅 officer 顯示導出連結（帶當前 category/sort）。

## Risks
- 大量導出記憶體：demo 資料量小，可接受；生產改串流（留後續）。
- 權限繞過：路由層校驗＋測試負向覆蓋。

## Migration
無 schema 變更；純新增路由＋模板條件。