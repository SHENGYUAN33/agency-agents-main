"""
AI Software Company — 主程式入口
啟動 Discord Bot 並連接 LangGraph 工作流引擎

執行方式：
    python orchestration/main.py
"""
import asyncio
from loguru import logger
from .config import settings
from .agent_loader import loader
from .discord_client import create_bot
from .agents import runner


async def handle_ceo_message(channel: str, author: str, content: str, message):
    """
    處理 CEO 在 #ceo-pm 的訊息
    這是整個 AI 公司的入口點
    """
    bot = message.guild._state._get_client()

    # 顯示正在處理
    async with message.channel.typing():

        logger.info(f"📋 CEO 指令：{content[:100]}")

        # PM 接收並回應
        pm_response = runner.run(
            agent_name="Product Manager",
            user_message=f"""
CEO {author} 在 #ceo-pm 發出以下指令：

{content}

請你作為 PM 分析這個需求，並執行以下動作：
1. 確認你理解了需求
2. 列出需要向 CEO 澄清的問題（如果有）
3. 初步說明你的規劃方向

記住：如果這是一個新的需求，你需要啟動 G0 Gate 確認流程。
""",
        )

        # 發送 PM 回應到 #ceo-pm
        await message.channel.send(
            f"**📋 Product Manager**\n\n{pm_response}"
        )

        # 通知 #task-updates
        await bot.send_message(
            "task-updates",
            f"📨 新指令收到 | CEO → PM | `{content[:50]}...`"
        )


async def startup():
    """啟動系統"""
    logger.info("🏢 AI Software Company 啟動中...")

    # 顯示 Agent 名冊
    loader.summary()

    logger.info(f"\n⚙️  設定確認：")
    logger.info(f"   公司：{settings.company.name}")
    logger.info(f"   CEO：{settings.company.ceo_name}")
    logger.info(f"   模型：{settings.anthropic.model}")
    logger.info(f"   Discord Server：{settings.discord.guild_id}")
    logger.info(f"   頻道數：{len([v for v in settings.channel_map.values() if v])}")

    # 建立並啟動 Discord Bot
    bot = create_bot(message_handler=handle_ceo_message)

    logger.info("\n🚀 Discord Bot 啟動中...")
    await bot.start(settings.discord.bot_token)


def main():
    """程式入口"""
    asyncio.run(startup())


if __name__ == "__main__":
    main()
