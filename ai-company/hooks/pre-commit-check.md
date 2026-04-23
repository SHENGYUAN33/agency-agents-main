# Hook: Pre-Commit Check

> AgentHub Hooks 概念移植。在 Agent 提交程式碼前自動執行的驗證。

## 觸發時機
每次 Engineering Agent 準備提交程式碼到 Git 時

## 檢查清單

### 🔴 強制阻擋（任何一項失敗即阻止 commit）
- [ ] 沒有 hardcode 的 API Key 或密碼
- [ ] 沒有 force push 到 main/master branch
- [ ] 單元測試通過（`npm test` 或 `pytest`）
- [ ] 型別檢查通過（如有 TypeScript/mypy）

### 🟡 警告（提醒但不阻擋）
- [ ] 測試覆蓋率 > 80%
- [ ] 沒有 TODO/FIXME 留在關鍵路徑
- [ ] commit message 格式正確

## 失敗處理
1. 列出具體失敗原因
2. 通知 Developer 修正
3. 修正完成後重新觸發 hook
4. 3 次失敗後通知 Tech Lead
