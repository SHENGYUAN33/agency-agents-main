# 🏢 AI 軟體公司 (AI Software Company)

> 一間由 AI Agent 組成的自主軟體開發公司。
> CEO：Yuan | 架構：agency-agents + AgentHub 設計哲學 + Python + Slack

---

## 公司組織

```
CEO (Yuan)
├── 秘書 Secretary              ← 直屬，全頻道監聽
├── Chief of Staff             ← 直屬，跨部門協調
│
├── 📋 Product 部門 (5人)
│   └── Product Manager (L1)、Sprint Prioritizer、Trend Researcher、
│       Feedback Synthesizer、Behavioral Nudge Engine
│
├── ⚙️  Engineering 部門 (17人)
│   └── Software Architect (L1)、Senior Developer、Frontend Developer、
│       Backend Architect、Mobile App Builder、AI Engineer、
│       Data Engineer、Database Optimizer、DevOps Automator、
│       SRE、Security Engineer、Code Reviewer、Git Workflow Master、
│       Technical Writer、Rapid Prototyper、Incident Response Commander、
│       Voice AI Integration Engineer
│
├── 🎨 Design 部門 (7人)
│   └── UX Architect (L1)、UI Designer、UX Researcher、
│       Brand Guardian、Visual Storyteller、Image Prompt Engineer、
│       Inclusive Visuals Specialist
│
├── 🧪 QA/Testing 部門 (7人)
│   └── Reality Checker (L1)、Evidence Collector、Test Results Analyzer、
│       Performance Benchmarker、API Tester、Accessibility Auditor、
│       Workflow Optimizer
│
├── 📅 Project Management 部門 (5人)
│   └── Senior Project Manager (L1)、Studio Producer、Project Shepherd、
│       Experiment Tracker、Jira Workflow Steward
│
├── 📣 Marketing 部門 (8人)
│   └── Growth Hacker (L1)、Content Creator、SEO Specialist、
│       Social Media Strategist、LinkedIn Content Creator、
│       App Store Optimizer、AI Citation Strategist、
│       Video Optimization Specialist
│
├── 💼 Sales 部門 (6人)
│   └── Outbound Strategist (L1)、Discovery Coach、Deal Strategist、
│       Proposal Strategist、Pipeline Analyst、Sales Engineer
│
├── 🔧 Operations 部門 (5人)
│   └── Infrastructure Maintainer (L1)、Support Responder、
│       Legal Compliance Checker、Finance Tracker、Compliance Auditor
│
├── 💰 Finance 部門 (4人)
│   └── Financial Analyst (L1)、Bookkeeper & Controller、
│       FP&A Analyst、Tax Strategist
│
└── 🔬 Specialized（按需調用）
    └── Agents Orchestrator、Workflow Architect、Blockchain Security Auditor、
        MCP Builder、Document Generator、Recruitment Specialist、
        Developer Advocate、Chief of Staff
```

**總計：73 個 Agent**

---

## Gate 品質關卡

| Gate | 說明 | 負責人 | CEO 確認 |
|------|------|--------|---------|
| G0 | 需求確認 | PM | ✅ |
| G1 | 設計審核 | Design Director | - |
| G2 | Code Review | Tech Lead | - |
| G3 | QA 驗收 | QA Lead | - |
| G4 | 文件審核 | PM | - |
| G5 | 部署前確認 | Tech Lead | ✅ |
| G6 | 正式上線 | PM | ✅ |

---

## 目錄結構

```
ai-company/
├── agents/          ← 所有 Agent 大腦定義（來自 agency-agents）
├── projects/        ← 客戶專案工作區（Agent 實際寫程式的地方）
├── .tasks/          ← 任務追蹤文件（AgentHub 概念）
├── .knowledge/      ← 公司共享知識庫
├── orchestration/   ← LangGraph 工作流引擎
├── slack_integration/ ← Slack Bot 連接層
├── dashboard/       ← Streamlit 即時監控介面
├── hooks/           ← 驗證機制（pre-commit 等）
├── skills/          ← SOP 標準流程文件
└── config/          ← 環境設定
```

---

## 技術棧

- **工作流引擎**：LangGraph (Python)
- **溝通介面**：Slack (MCP)
- **Agent 執行**：Anthropic API + Claude Code CLI
- **專案管理 Dashboard**：Notion (MCP)
- **即時監控**：Streamlit
- **記憶層**：MCP Memory
- **檔案監控**：Python watchdog

---

## 快速開始

1. 複製 `config/.env.example` 為 `config/.env` 並填入設定
2. 安裝依賴：`pip install -r requirements.txt`
3. 建立 Slack 頻道（參考 `docs/slack-setup.md`）
4. 啟動系統：`python orchestration/main.py`
5. 打開 Streamlit：`streamlit run dashboard/app.py`

---

## Slack 頻道

| 頻道 | 用途 |
|------|------|
| #ceo-pm | CEO 與 PM 的主要對話 |
| #leadership | CEO + 所有 L1 主管 |
| #engineering | 工程部門討論 |
| #design | 設計部門討論 |
| #product | 產品部門討論 |
| #qa | QA 部門討論 |
| #project-management | 專案管理討論 |
| #marketing | 行銷部門討論 |
| #sales | 業務部門討論 |
| #operations | 運營部門討論 |
| #finance | 財務部門討論 |
| #daily-reports | 秘書每日報告 |
| #meeting-records | 秘書會議記錄 |
| #bugs-and-pitfalls | 踩坑知識庫通知 |
| #task-updates | 任務狀態自動更新 |
