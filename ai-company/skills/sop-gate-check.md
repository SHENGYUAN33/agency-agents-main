# SOP: Gate Check（品質關卡檢查）

> AgentHub 概念移植。每個 Gate 的標準操作程序。

## Gate 定義

| Gate | 名稱 | 負責人 | 需 CEO 確認 |
|------|------|--------|------------|
| G0 | 需求確認 | PM | ✅ 是 |
| G1 | 設計審核 | Design Director | 否 |
| G2 | Code Review | Tech Lead + Code Reviewer | 否 |
| G3 | QA 驗收 | QA Lead (Reality Checker) | 否 |
| G4 | 文件審核 | PM | 否 |
| G5 | 部署前確認 | Tech Lead → CEO | ✅ 是 |
| G6 | 正式上線 | PM → CEO | ✅ 是 |

## G0：需求確認 SOP

1. PM 收到 CEO 需求
2. PM 整理需求文件，列出所有不確定點
3. PM 在 #ceo-pm 發出確認請求，格式：
   ```
   🔐 G0 需求確認 — [專案名稱]
   
   需求摘要：[一段話]
   
   確認問題：
   1. [問題一]
   2. [問題二]
   
   請 CEO 確認後，我們將開始規劃。
   ```
4. CEO 回覆確認 → PM 通知 #leadership 開始規劃

## G2：Code Review SOP

1. Developer 完成功能，在 #engineering 通知 Code Reviewer
2. Code Reviewer 審查：可讀性、安全性、效能、測試覆蓋
3. 結果：
   - APPROVED → 通知 QA Lead 進行 G3
   - NEEDS WORK → 列出修改項目，Developer 修改後重新提交

## G3：QA 驗收 SOP

1. QA Lead (Reality Checker) 收到通知
2. 執行測試清單：功能測試、邊界測試、效能測試、API 測試
3. 結果：
   - APPROVED → 通知 PM 進行 G4
   - NEEDS WORK → 列出失敗項目，回到 Developer 修復（最多重試 3 次）
   - 3 次仍失敗 → 上報 PM，PM 通知 CEO

## G5：部署前確認 SOP

1. Tech Lead 確認部署清單完整
2. 在 #ceo-pm 通知 CEO，格式：
   ```
   🔐 G5 部署確認 — [專案名稱]
   
   ✅ QA 驗收通過
   ✅ 文件完整
   ✅ 部署腳本就緒
   
   環境：[staging/production]
   預計部署時間：[time]
   
   請 CEO 批准部署。
   ```
3. CEO 確認 → DevOps 執行部署

## G6：正式上線 SOP

1. 部署完成後，PM 在 #ceo-pm 報告
2. 格式：
   ```
   🎉 G6 上線確認 — [專案名稱]
   
   部署狀態：✅ 成功
   上線時間：[datetime]
   
   功能清單：
   • [feature 1] ✅
   • [feature 2] ✅
   
   請 CEO 最終確認上線。
   ```
3. CEO 確認 → 專案標記完成，秘書更新 project-status.md
