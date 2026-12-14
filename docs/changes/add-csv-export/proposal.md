# Proposal・add-csv-export（REQ-01 / Issue#1）

## Why
公共服務查詢／預約 Web 需讓授權人員離線歸檔當前查詢結果；現無導出能力。

## What
新增 `/export` CSV 導出＋權限校驗＋前端按鈕（僅 officer 可見）。

## Scope
- In：/export 路由、officer/guest 權限、遵守 category 篩選、UTF-8 BOM、表頭、前端按鈕可見性、pytest 正負向。
- Out：XLSX／其他格式、排程導出、審計日誌（留 challenge／後續）。

## Impact
app.py（路由+權限）、templates/index.html（按鈕）、tests/test_export.py（新增）。