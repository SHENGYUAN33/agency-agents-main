"""
Agent 大腦載入器
從 agents/ 目錄讀取所有 .md 定義文件，解析 YAML frontmatter
"""
import frontmatter
from pathlib import Path
from dataclasses import dataclass, field
from typing import Optional

AGENTS_DIR = Path(__file__).parent.parent / "agents"


@dataclass
class AgentDefinition:
    """一個 Agent 的完整定義"""
    name: str
    description: str
    emoji: str
    color: str
    vibe: str
    system_prompt: str          # .md 的完整內容（作為 system prompt）
    department: str             # 所在部門（從目錄名稱推斷）
    file_path: Path
    services: list = field(default_factory=list)

    def __repr__(self):
        return f"{self.emoji} {self.name} ({self.department})"


class AgentLoader:
    """載入並管理所有 Agent 定義"""

    def __init__(self):
        self._agents: dict[str, AgentDefinition] = {}
        self._load_all()

    def _load_all(self):
        """掃描 agents/ 目錄，載入所有 .md 文件"""
        count = 0
        for dept_dir in AGENTS_DIR.iterdir():
            if not dept_dir.is_dir():
                continue
            department = dept_dir.name

            for md_file in dept_dir.glob("*.md"):
                try:
                    post = frontmatter.load(str(md_file))
                    meta = post.metadata

                    agent = AgentDefinition(
                        name=meta.get("name", md_file.stem),
                        description=meta.get("description", ""),
                        emoji=meta.get("emoji", "🤖"),
                        color=meta.get("color", "gray"),
                        vibe=meta.get("vibe", ""),
                        system_prompt=post.content,
                        department=department,
                        file_path=md_file,
                        services=meta.get("services", []),
                    )

                    # 用名稱和部門都能查到
                    self._agents[agent.name] = agent
                    self._agents[f"{department}/{md_file.stem}"] = agent
                    count += 1

                except Exception as e:
                    print(f"⚠️  載入失敗：{md_file} → {e}")

        print(f"✅ 已載入 {count} 個 Agent 定義")

    def get(self, name: str) -> Optional[AgentDefinition]:
        """取得單一 Agent 定義"""
        return self._agents.get(name)

    def get_department(self, department: str) -> list[AgentDefinition]:
        """取得某部門的所有 Agent"""
        seen = set()
        result = []
        for agent in self._agents.values():
            if agent.department == department and agent.name not in seen:
                seen.add(agent.name)
                result.append(agent)
        return result

    def list_all(self) -> list[AgentDefinition]:
        """列出所有 Agent（不重複）"""
        seen = set()
        result = []
        for agent in self._agents.values():
            if agent.name not in seen:
                seen.add(agent.name)
                result.append(agent)
        return sorted(result, key=lambda a: (a.department, a.name))

    def summary(self):
        """印出所有 Agent 摘要"""
        by_dept: dict[str, list] = {}
        for agent in self.list_all():
            by_dept.setdefault(agent.department, []).append(agent)

        print("\n🏢 公司 Agent 名冊")
        print("=" * 40)
        total = 0
        for dept, agents in sorted(by_dept.items()):
            print(f"\n📁 {dept} ({len(agents)} 人)")
            for a in agents:
                print(f"   {a.emoji} {a.name}")
            total += len(agents)
        print(f"\n合計：{total} 個 Agent")


# 全域 Agent 載入器單例
loader = AgentLoader()
