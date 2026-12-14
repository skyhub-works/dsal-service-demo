# Issue #2（BUG-01）：日期升序排序實際返回降序

## 復現
1. 開啟列表，日期排序選「升序」（?sort=asc）。
2. 觀察：列表仍按日期降序排列。

## 期望
升序返回升序；降序不變；其他篩選／分頁回歸不變。

## 根因線索
models.query_appointments 之 order 恒為 DESC（ascending 被忽略）。

## 驗收標準
- [ ] 補回歸測試：asc 升序、desc 降序、篩選/分頁不變（先紅後綠）。
- [ ] 最小修復；commit 關聯本 Issue。
- [ ] CI 綠＋staging 驗證。
- [ ] Web 截圖排序前後對比（紅框）。
- [ ] 回填本 Issue＋人工審批 close。

## labels
bug, sort, web