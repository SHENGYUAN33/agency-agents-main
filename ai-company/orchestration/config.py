"""
系統設定管理
從 config/.env 讀取所有設定
"""
from pydantic_settings import BaseSettings
from pydantic import Field
from pathlib import Path

ENV_PATH = Path(__file__).parent.parent / "config" / ".env"

class DiscordSettings(BaseSettings):
    bot_token: str = Field(alias="DISCORD_BOT_TOKEN")
    guild_id: str = Field(alias="DISCORD_GUILD_ID")

    # 頻道 ID
    ch_ceo_pm: str = Field("", alias="DISCORD_CHANNEL_CEO_PM")
    ch_leadership: str = Field("", alias="DISCORD_CHANNEL_LEADERSHIP")
    ch_engineering: str = Field("", alias="DISCORD_CHANNEL_ENGINEERING")
    ch_design: str = Field("", alias="DISCORD_CHANNEL_DESIGN")
    ch_product: str = Field("", alias="DISCORD_CHANNEL_PRODUCT")
    ch_qa: str = Field("", alias="DISCORD_CHANNEL_QA")
    ch_project_management: str = Field("", alias="DISCORD_CHANNEL_PROJECT_MANAGEMENT")
    ch_marketing: str = Field("", alias="DISCORD_CHANNEL_MARKETING")
    ch_sales: str = Field("", alias="DISCORD_CHANNEL_SALES")
    ch_operations: str = Field("", alias="DISCORD_CHANNEL_OPERATIONS")
    ch_finance: str = Field("", alias="DISCORD_CHANNEL_FINANCE")
    ch_daily_reports: str = Field("", alias="DISCORD_CHANNEL_DAILY_REPORTS")
    ch_meeting_records: str = Field("", alias="DISCORD_CHANNEL_MEETING_RECORDS")
    ch_bugs_pitfalls: str = Field("", alias="DISCORD_CHANNEL_BUGS_PITFALLS")
    ch_task_updates: str = Field("", alias="DISCORD_CHANNEL_TASK_UPDATES")

    model_config = {"env_file": str(ENV_PATH), "extra": "ignore"}


class AnthropicSettings(BaseSettings):
    api_key: str = Field(alias="ANTHROPIC_API_KEY")
    model: str = Field("claude-opus-4-5", alias="ANTHROPIC_MODEL")
    fast_model: str = Field("claude-haiku-4-5-20251001", alias="ANTHROPIC_FAST_MODEL")

    model_config = {"env_file": str(ENV_PATH), "extra": "ignore"}


class CompanySettings(BaseSettings):
    name: str = Field("AI Software Company", alias="COMPANY_NAME")
    ceo_name: str = Field("Yuan", alias="CEO_NAME")
    daily_report_time: str = Field("18:00", alias="DAILY_REPORT_TIME")
    timezone: str = Field("Asia/Taipei", alias="TIMEZONE")
    projects_base_dir: str = Field("./projects", alias="PROJECTS_BASE_DIR")

    model_config = {"env_file": str(ENV_PATH), "extra": "ignore"}


class Settings:
    """統一設定入口"""
    def __init__(self):
        self.discord = DiscordSettings()
        self.anthropic = AnthropicSettings()
        self.company = CompanySettings()

    @property
    def channel_map(self) -> dict:
        """頻道名稱 → 頻道 ID 的對應表"""
        return {
            "ceo-pm":             self.discord.ch_ceo_pm,
            "leadership":         self.discord.ch_leadership,
            "engineering":        self.discord.ch_engineering,
            "design":             self.discord.ch_design,
            "product":            self.discord.ch_product,
            "qa":                 self.discord.ch_qa,
            "project-management": self.discord.ch_project_management,
            "marketing":          self.discord.ch_marketing,
            "sales":              self.discord.ch_sales,
            "operations":         self.discord.ch_operations,
            "finance":            self.discord.ch_finance,
            "daily-reports":      self.discord.ch_daily_reports,
            "meeting-records":    self.discord.ch_meeting_records,
            "bugs-and-pitfalls":  self.discord.ch_bugs_pitfalls,
            "task-updates":       self.discord.ch_task_updates,
        }


# 全域設定單例
settings = Settings()
