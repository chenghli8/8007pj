from pathlib import Path
from typing import List


class SimpleDocRetriever:
    def __init__(self, kb_path: Path) -> None:
        # 这里直接读取本地文档，适合学生项目演示和离线运行。
        self.kb_path = kb_path
        self.lines = kb_path.read_text(encoding="utf-8", errors="ignore").splitlines()

    def retrieve(self, query: str, top_k: int = 6) -> List[str]:
        # 非正式检索：按词重叠粗略排序，足够用于说明“证据绑定”的流程。
        query_tokens = set(query.lower().split())
        scored = []
        for line in self.lines:
            line_tokens = set(line.lower().split())
            overlap = len(query_tokens.intersection(line_tokens))
            if overlap > 0:
                scored.append((overlap, line.strip()))

        scored.sort(key=lambda x: x[0], reverse=True)
        return [text for _, text in scored[:top_k] if text]
