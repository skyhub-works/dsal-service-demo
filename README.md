# dsal-service-demo（脫敏・僅 Web）

公共服務查詢／預約 Web 演示系統。一庫两用：DSAL 培訓案例＋TTT A 赛道認證案例。

## 種子狀態
- **BUG-01（既有缺陷）**：列表日期升序（asc）實際返回降序。見 models.query_appointments。
- **REQ-01（功能需求・未實現）**：/export CSV 導出＋權限校驗（officer 可／guest 403／遵守篩選／UTF-8 BOM）。
- 基線測試綠（asc 與 export 尚未覆蓋／實現，live 閉環時 TDD 補紅→綠）。

## 運行
```
pip install -r requirements.txt
python app.py        # http://127.0.0.1:5000
pytest -q            # 綠基線
```
角色切換：/login/officer、/login/guest。

## CI/CD
.github/workflows/ci.yml：PR/push 跑 pytest；main 觸發 staging 部署（STAGING_DEPLOY_HOOK secret，品牌不限）。

## 截圖證據
scripts/screenshot.py：Playwright Web 視口（1280/1024）before/after＋紅框；需 `pip install playwright pillow && playwright install chromium`。

## 工單與回填
docs/issues/issue-1/2 為 GitHub Issues 模板；Qoder 經 GitHub MCP 讀單／回填（狀態/commit/測試/截圖/驗收），close 保留人工審批。

## 沉澱
.qoder/rules/coding.md 為規範種子；live 現場沉澱可复用 Skill（export-feature / regression-check）。