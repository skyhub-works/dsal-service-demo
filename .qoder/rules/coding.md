# 編碼規範（種子・live 現場補充沉澱）

- 命名：snake_case；路由語義化；模板與靜態分目錄。
- 測試：新功能/修復須先補紅測試再實現/修復（TDD）；回歸覆蓋篩選/分頁/排序。
- 權限：涉及導出/敏感操作須校驗角色（officer/guest）；guest 拒絕 403。
- 安全：不得硬編碼真實密鑰；demo secret 僅佔位；輸入須校驗。
- 提交：commit 關聯工單 Issue#；PR 須 CI 綠＋review；close 保留人工審批。
- 證據：截圖（Web 視口＋紅框前後）、測試報告、CI/staging URL 回填工單。