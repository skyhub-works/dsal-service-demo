# Spec・csv-export

## Requirement: CSV 導出（權限校驗）
### Scenario: officer 導出當前篩選
- WHEN officer 請求 /export?category=X
- THEN 200；text/csv；Content-Disposition attachment
- AND 內容含 BOM＋表頭 id,category,title,date,status
- AND 行僅含 category=X（遵守篩選）

### Scenario: guest 拒絕
- WHEN guest 請求 /export
- THEN 403

### Scenario: 按鈕可見性
- WHEN officer 檢視列表
- THEN 見導出按鈕
- WHEN guest 檢視列表
- THEN 不見導出按鈕