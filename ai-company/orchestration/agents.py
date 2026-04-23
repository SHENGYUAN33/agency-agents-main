"""
Agent 執行引擎
每個 Agent 用 Anthropic API 執行，大腦來自 agency-agents .md 定義
"""
import anthropic
from loguru import logger
from .config import settings
from .agent_loader import loader, AgentDefinition


class AgentRunner:
    """執行單一 Agent 的對話"""

    def __init__(self):
        self.client = anthropic.Anthropic(api_key=settings.anthropic.api_key)

    def run(
        self,
        agent_name: str,
        user_message: str,
        history: list[dict] = None,
        context: str = "",
    ) -> str:
        """
        執行 Agent，回傳回應文字

        agent_name: Agent 名稱（對應 agents/ 目錄的定義）
        user_message: 傳給 Agent 的訊息
        history: 之前的對話歷史 [{"role": "user/assistant", "content": "..."}]
        context: 額外的情境資訊（任務文件、知識庫內容等）
        """
        agent = loader.get(agent_name)
        if not agent:
            logger.error(f"找不到 Agent：{agent_name}")
            return f"❌ 系統錯誤：找不到 Agent '{agent_name}'"

        # 建立 system prompt：Agent 大腦 + 公司情境
        system_prompt = f"""你是 AI Software Company 的 {agent.name}。

{agent.system_prompt}

---
公司情境：
- 公司名稱：{settings.company.name}
- CEO：{settings.company.ceo_name}
- 你的部門：{agent.department}
- 溝通頻道：Discord

{f'額外情境：{context}' if context else ''}

重要規則：
- 用繁體中文回應（除非對方用其他語言）
- 回應要簡潔明確，直接說重點
- 遇到需要 CEO 確認的事項，明確標示 [需要 CEO 確認]
- 完成任務時，明確說明交付了什麼
"""

        messages = history or []
        messages = messages + [{"role": "user", "content": user_message}]

        logger.info(f"🤖 {agent.emoji} {agent.name} 正在回應...")

        response = self.client.messages.create(
            model=settings.anthropic.model,
            max_tokens=2048,
            system=system_prompt,
            messages=messages,
        )

        reply = response.content[0].text
        logger.info(f"   回應長度：{len(reply)} 字元")
        return reply

    def run_fast(self, agent_name: str, user_message: str) -> str:
        """
        快速執行（用較小的模型）
        適合：秘書整理、路由判斷、簡單回覆
        """
        agent = loader.get(agent_name)
        if not agent:
            return f"❌ 找不到 Agent：{agent_name}"

        system_prompt = agent.system_prompt

        response = self.client.messages.create(
            model=settings.anthropic.fast_model,
            max_tokens=1024,
            system=system_prompt,
            messages=[{"role": "user", "content": user_message}],
        )

        return response.content[0].text


# 全域 Agent 執行器
runner = AgentRunner()
