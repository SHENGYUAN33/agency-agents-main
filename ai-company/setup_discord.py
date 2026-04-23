"""
AI Software Company — Discord 設定腳本
在你自己的電腦上執行：python3 setup_discord.py

功能：
1. 驗證 Bot Token
2. 列出所有已建立的頻道
3. 自動建立還沒建的頻道
4. 把頻道 ID 寫入 config/.env
"""

import requests
import os
import sys

# ─── 設定區 ───────────────────────────────────────────
BOT_TOKEN = os.environ.get("DISCORD_BOT_TOKEN", "")

# 需要建立的頻道（名稱 → 環境變數 key）
REQUIRED_CHANNELS = {
    "ceo-pm":               "DISCORD_CHANNEL_CEO_PM",
    "leadership":           "DISCORD_CHANNEL_LEADERSHIP",
    "engineering":          "DISCORD_CHANNEL_ENGINEERING",
    "design":               "DISCORD_CHANNEL_DESIGN",
    "product":              "DISCORD_CHANNEL_PRODUCT",
    "qa":                   "DISCORD_CHANNEL_QA",
    "project-management":   "DISCORD_CHANNEL_PROJECT_MANAGEMENT",
    "marketing":            "DISCORD_CHANNEL_MARKETING",
    "sales":                "DISCORD_CHANNEL_SALES",
    "operations":           "DISCORD_CHANNEL_OPERATIONS",
    "finance":              "DISCORD_CHANNEL_FINANCE",
    "daily-reports":        "DISCORD_CHANNEL_DAILY_REPORTS",
    "meeting-records":      "DISCORD_CHANNEL_MEETING_RECORDS",
    "bugs-and-pitfalls":    "DISCORD_CHANNEL_BUGS_PITFALLS",
    "task-updates":         "DISCORD_CHANNEL_TASK_UPDATES",
}

# ─── Discord API ───────────────────────────────────────
BASE_URL = "https://discord.com/api/v10"
headers = {
    "Authorization": f"Bot {BOT_TOKEN}",
    "Content-Type": "application/json"
}

def api_get(path):
    r = requests.get(f"{BASE_URL}{path}", headers=headers)
    return r

def api_post(path, data):
    r = requests.post(f"{BASE_URL}{path}", headers=headers, json=data)
    return r

# ─── 主程式 ───────────────────────────────────────────
def main():
    print("🤖 AI Software Company — Discord 設定腳本")
    print("=" * 50)

    # 1. 驗證 Token
    print("\n1️⃣  驗證 Bot Token...")
    me = api_get("/users/@me")
    if me.status_code != 200:
        print(f"❌ Token 無效！狀態碼：{me.status_code}")
        print("   請重新 Reset Token 並更新腳本中的 BOT_TOKEN")
        sys.exit(1)
    bot_name = me.json()["username"]
    print(f"✅ Bot 驗證成功：{bot_name}")

    # 2. 取得 Server 列表
    print("\n2️⃣  取得 Server 清單...")
    guilds = api_get("/users/@me/guilds")
    if guilds.status_code != 200:
        print(f"❌ 無法取得 Server 清單：{guilds.status_code}")
        sys.exit(1)

    guild_list = guilds.json()
    if not guild_list:
        print("❌ Bot 還沒加入任何 Server！")
        print("   請先用 OAuth2 URL 邀請 Bot 進入你的 Server")
        sys.exit(1)

    # 3. 選擇 Server（如果有多個）
    if len(guild_list) == 1:
        guild = guild_list[0]
    else:
        print("\n找到多個 Server，請選擇：")
        for i, g in enumerate(guild_list):
            print(f"  [{i}] {g['name']}")
        choice = int(input("輸入數字選擇："))
        guild = guild_list[choice]

    GUILD_ID = guild["id"]
    print(f"✅ 使用 Server：{guild['name']} (ID: {GUILD_ID})")

    # 4. 取得現有頻道
    print("\n3️⃣  取得現有頻道...")
    channels_resp = api_get(f"/guilds/{GUILD_ID}/channels")
    if channels_resp.status_code != 200:
        print(f"❌ 無法取得頻道清單：{channels_resp.status_code}")
        sys.exit(1)

    existing = {ch["name"]: ch["id"] for ch in channels_resp.json() if ch["type"] == 0}
    print(f"   現有文字頻道：{len(existing)} 個")

    # 5. 建立缺少的頻道
    print("\n4️⃣  建立缺少的頻道...")
    channel_ids = {}

    for ch_name, env_key in REQUIRED_CHANNELS.items():
        if ch_name in existing:
            channel_ids[env_key] = existing[ch_name]
            print(f"   ✅ #{ch_name} 已存在 (ID: {existing[ch_name]})")
        else:
            resp = api_post(f"/guilds/{GUILD_ID}/channels", {
                "name": ch_name,
                "type": 0  # 文字頻道
            })
            if resp.status_code == 201:
                new_id = resp.json()["id"]
                channel_ids[env_key] = new_id
                print(f"   🆕 #{ch_name} 建立成功 (ID: {new_id})")
            else:
                print(f"   ❌ #{ch_name} 建立失敗：{resp.status_code} {resp.text}")

    # 6. 寫入 .env 檔案
    print("\n5️⃣  寫入 config/.env ...")

    script_dir = os.path.dirname(os.path.abspath(__file__))
    env_path = os.path.join(script_dir, "config", ".env")
    os.makedirs(os.path.dirname(env_path), exist_ok=True)

    env_content = f"""# ============================================
# AI 軟體公司 — 環境變數設定
# 自動生成於 setup_discord.py
# 注意：此檔案不可 commit 進 git！
# ============================================

# ── Anthropic API ──────────────────────────
ANTHROPIC_API_KEY=請填入你的Anthropic API Key
ANTHROPIC_MODEL=claude-opus-4-5
ANTHROPIC_FAST_MODEL=claude-haiku-4-5-20251001

# ── Discord ────────────────────────────────
DISCORD_BOT_TOKEN={BOT_TOKEN}
DISCORD_GUILD_ID={GUILD_ID}

# Discord 頻道 ID（自動填入）
"""
    for env_key, ch_id in channel_ids.items():
        env_content += f"{env_key}={ch_id}\n"

    env_content += f"""
# ── Notion ─────────────────────────────────
NOTION_API_KEY=請填入你的Notion API Key
NOTION_PROJECTS_DB_ID=
NOTION_TASKS_DB_ID=
NOTION_AGENTS_DB_ID=
NOTION_DAILY_REPORTS_DB_ID=

# ── 系統設定 ───────────────────────────────
COMPANY_NAME=AI Software Company
CEO_NAME=Yuan
DAILY_REPORT_TIME=18:00
TIMEZONE=Asia/Taipei
PROJECTS_BASE_DIR=./projects

# ── Dashboard ──────────────────────────────
DASHBOARD_PORT=8501
DASHBOARD_HOST=localhost
"""

    with open(env_path, "w", encoding="utf-8") as f:
        f.write(env_content)

    print(f"✅ 已寫入：{env_path}")

    # 7. 發送測試訊息
    print("\n6️⃣  發送測試訊息到 #ceo-pm ...")
    ceo_pm_id = channel_ids.get("DISCORD_CHANNEL_CEO_PM")
    if ceo_pm_id:
        test_msg = api_post(f"/channels/{ceo_pm_id}/messages", {
            "content": "🏢 **AI Software Company 系統初始化完成！**\n\n所有頻道已建立完成，Bot 已就緒。\nCEO Yuan，歡迎來到你的 AI 軟體公司！"
        })
        if test_msg.status_code == 200:
            print("✅ 測試訊息發送成功！去 Discord 確認看看")
        else:
            print(f"⚠️  測試訊息發送失敗：{test_msg.status_code}")

    # 完成
    print("\n" + "=" * 50)
    print("🎉 Discord 設定完成！")
    print(f"   Server：{guild['name']}")
    print(f"   頻道數：{len(channel_ids)} 個")
    print(f"   設定檔：config/.env")
    print("\n⚠️  提醒：請在 Discord Developer Portal 重新 Reset Token")
    print("   因為 Token 已在聊天室暴露，建議換一個新的")
    print("   換完後更新 config/.env 裡的 DISCORD_BOT_TOKEN")

if __name__ == "__main__":
    main()
