# SOP: Task Dispatch（任務分派流程）

> 任何任務從 CEO 到執行 Agent 的標準流程。

## 任務檔案格式

每個任務存為 `.tasks/sprint-N/T[ID]-[名稱].md`

```markdown
---
id: T001
title: [任務標題]
project: [專案名稱]
sprint: 1
assigned_to: [Agent 名稱]
department: [部門]
status: pending | in_progress | blocked | review | completed
priority: critical | high | medium | low
created_by: [PM or Tech Lead]
created_at: [datetime]
due_date: [date]
gate: G[N]
---

## 任務描述
[清楚說明要做什麼]

## 驗收標準 (Definition of Done)
- [ ] 條件一
- [ ] 條件二
- [ ] 測試通過

## 相依任務
- 依賴：[T00X]（必須先完成）
- 解鎖：[T00X]（完成後可開始）

## 工作記錄
[Agent 在此記錄工作進度]

## 阻塞記錄
[遇到阻塞時記錄原因和處理方式]
```

## 任務狀態流轉

```
pending → in_progress → review → completed
              ↓
           blocked → in_progress（解除阻塞後）
```

## 分派規則

- PM 負責建立任務並分派給 L1 主管
- L1 主管可以拆分任務並分派給 L2 執行者
- L2 執行者不能直接跨部門請求（必須透過 L1）
- 任何 Agent 遇到阻塞，先在部門內討論，無法解決才上報 L1，L1 無法解決才報 PM，PM 真的無法解決才報 CEO
