# Issue #1（REQ-01）：查詢結果 CSV 導出（含權限校驗）

## 背景
公共服務查詢／預約 Web 需讓授權人員導出當前查詢結果作離線歸檔。

## 需求
- 新增 `/export`：返回當前篩選條件下之查詢結果 CSV。
- 權限：僅 officer 角色可導出；guest 請求返回 403。
- CSV 含表頭（id,category,title,date,status）；UTF-8 BOM（Excel 兼容）。
- 導出遵守當前 category 篩選；前端導出按鈕僅 officer 可見。

## 驗收標準
- [ ] pytest 正向：officer 導出內容/表頭/BOM/篩選一致。
- [ ] pytest 負向：guest 導出 403。
- [ ] 前端按鈕僅 officer 可見（Web 截圖前後對比）。
- [ ] CI 綠＋staging 部署驗證。
- [ ] 回填本 Issue（狀態/commit/測試/截圖/驗收），close 保留人工審批。

## labels
requirement, csv-export, permission