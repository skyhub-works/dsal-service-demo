# Tasks・add-csv-export

- [x] T1 補紅測試 tests/test_export.py（guest 403／officer 200+BOM+表頭+篩選／按鈕可見性）→ 確認紅
- [x] T2 實現 /export（權限+篩選+BOM+表頭+headers）→ 綠
- [x] T3 前端按鈕僅 officer 可見 → 綠
- [x] T4 回歸：既有 4 測試仍綠
- [ ] T5 Web 截圖前後對比（紅框）→ evidence/（playwright）
- [x] T6 CI/staging 驗證：staging=https://dsal-service-demo-staging.onrender.com（/ =200、guest /export =403）；CI deploy job 經 STAGING_DEPLOY_HOOK 觸發
- [ ] T7 回填 Issue#1＋人工審批（待遠端）
- [x] T8 歸檔＋同步最終 spec → docs/specs/csv-export.md