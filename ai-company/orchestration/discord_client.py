"""
Discord Bot 客戶端
負責：接收訊息、發送訊息、路由到正確的 Agent
"""
import discord
import asyncio
from loguru import logger
from .config import settings


class CompanyBot(discord.Client):
    """AI 軟體公司的 Discord Bot"""

    def __init__(self, message_handler=None):
        intents = discord.Intents.default()
        intents.message_content = True
        intents.members = True
        super().__init__(intents=intents)

        # 訊息處理器（由 orchestration engine 注入）
        self.message_handler = message_handler
        self.channel_map = settings.channel_map

    async def on_ready(self):
        logger.info(f"✅ Bot 上線：{self.user}")
        logger.info(f"   Server：{settings.company.name}")

        # 發送上線通知到 #task-updates
        await self.send_message(
            "task-updates",
            "🟢 **AI Software Company 系統上線**\n所有 Agent 待命中，等待 CEO 指令。"
        )

    async def on_message(self, message: discord.Message):
        # 忽略 Bot 自己的訊息
        if message.author.bot:
            return

        channel_name = message.channel.name
        author = message.author.display_name
        content = message.content

        logger.info(f"📨 [{channel_name}] {author}: {content[:50]}...")

        # 只處理 CEO 在 #ceo-pm 的訊息（MVP 階段）
        if channel_name == "ceo-pm" and self.message_handler:
            await self.message_handler(
                channel=channel_name,
                author=author,
                content=content,
                message=message
            )

    async def send_message(self, channel_name: str, content: str):
        """發送訊息到指定頻道"""
        channel_id = self.channel_map.get(channel_name)
        if not channel_id:
            logger.warning(f"⚠️  找不到頻道：{channel_name}")
            return

        channel = self.get_channel(int(channel_id))
        if channel:
            await channel.send(content)
        else:
            logger.warning(f"⚠️  無法取得頻道物件：{channel_name}")

    async def send_typing(self, channel_name: str):
        """顯示正在輸入狀態"""
        channel_id = self.channel_map.get(channel_name)
        if channel_id:
            channel = self.get_channel(int(channel_id))
            if channel:
                async with channel.typing():
                    await asyncio.sleep(1)


def create_bot(message_handler=None) -> CompanyBot:
    """建立並回傳 Bot 實例"""
    return CompanyBot(message_handler=message_handler)
