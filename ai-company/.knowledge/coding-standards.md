# 公司程式碼標準 (Coding Standards)

> 所有 Engineering Agent 必須遵守本文件的規範。
> 最後更新：初始版本（待各專案細化補充）

## 通用原則

- 程式碼必須可讀、可維護、可測試
- 每個函式只做一件事（Single Responsibility）
- 寫程式碼前先想清楚介面，再實作細節
- 不確定的地方先問 Tech Lead，不要自己猜

## 命名規範

- 變數、函式：camelCase（JS/TS）或 snake_case（Python）
- 類別：PascalCase
- 常數：UPPER_SNAKE_CASE
- 檔案名稱：kebab-case

## 版本控制規範

- 每個功能開獨立 branch：`feature/[功能名稱]`
- Bug 修復：`fix/[bug描述]`
- Commit message 格式：`[type]: [描述]`
  - type: feat / fix / docs / refactor / test / chore
- 每個 PR 必須通過 Code Review（Code Reviewer Agent）才能合併

## 測試規範

- 每個新功能必須附帶單元測試
- 測試覆蓋率目標：>80%
- API 端點必須有整合測試
- 合併前必須通過 QA Lead 的 G3 Gate

## 安全規範

- 不得將 API Key、密碼、憑證 hardcode 進程式碼
- 所有敏感設定透過環境變數（.env）管理
- 對外 API 必須實作身份驗證
- 重要功能需要 Security Engineer 審核

## 待補充

各專案可在此加入專案特定的技術規範（框架版本、套件選擇等）
