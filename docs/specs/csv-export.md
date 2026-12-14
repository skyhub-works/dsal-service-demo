# Spec・csv-export（最終・歸檔同步）

> 由 docs/changes/add-csv-export/specs/csv-export/spec.md 歸檔同步；為當前能力之最終規格（文檔性質；可執行事實源＝tests/test_export.py）。

## Requirement: CSV 導出（權限校驗）
- officer 請求 /export（可帶 category/sort）→ 200 text/csv＋attachment；內容含 BOM＋表頭 id,category,title,date,status；遵守當前 category 篩選；全量（不分頁）。
- guest 請求 /export → 403。
- 列表頁導出按鈕僅 officer 可見（帶當前 category/sort）。

## 驗證
- tests/test_export.py：guest 403／officer 200+BOM+表頭／篩選一致／按鈕可見性。
- 回歸 tests/test_app.py 仍綠。