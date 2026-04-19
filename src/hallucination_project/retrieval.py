import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple


@dataclass
class RAGChunk:
    # 统一的知识片段结构，支持 markdown 与 jsonl 两种来源。
    text: str
    source: str
    tags: List[str]
    priority: float = 1.0


class SimpleDocRetriever:
    def __init__(self, kb_path: Path) -> None:
        # 本地 RAG：支持 markdown 与 jsonl，适合学生项目离线存储。
        self.kb_path = kb_path
        self.chunks = self._load_chunks(kb_path)

    def _load_chunks(self, kb_path: Path) -> List[RAGChunk]:
        if kb_path.suffix.lower() == ".jsonl":
            return self._load_jsonl_chunks(kb_path)
        return self._load_markdown_chunks(kb_path)

    def _load_jsonl_chunks(self, kb_path: Path) -> List[RAGChunk]:
        chunks: List[RAGChunk] = []
        for line in kb_path.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError:
                continue

            text = str(row.get("text", "")).strip()
            if not text:
                continue

            tags = row.get("tags", [])
            if isinstance(tags, str):
                tags = [tags]

            source = str(row.get("source", kb_path.name))
            priority = float(row.get("priority", 1.0))
            chunks.append(RAGChunk(text=text, source=source, tags=[str(t) for t in tags], priority=priority))
        return chunks

    def _load_markdown_chunks(self, kb_path: Path) -> List[RAGChunk]:
        chunks: List[RAGChunk] = []
        for raw_line in kb_path.read_text(encoding="utf-8", errors="ignore").splitlines():
            text = raw_line.strip()
            if not text or text.startswith("#"):
                continue
            chunks.append(RAGChunk(text=text, source=kb_path.name, tags=[], priority=1.0))
        return chunks

    def _tokenize(self, text: str) -> List[str]:
        # 统一分词，兼容代码符号与自然语言。
        return [tok for tok in re.split(r"[^a-zA-Z0-9_\.]+", text.lower()) if tok]

    def _score_chunk(self, query_tokens: List[str], chunk: RAGChunk) -> float:
        line_tokens = set(self._tokenize(chunk.text))
        query_set = set(query_tokens)
        overlap = len(query_set.intersection(line_tokens))

        if overlap == 0:
            return 0.0

        # 标签与来源做轻量加权，让高质量来源更容易被召回。
        tag_bonus = 0.0
        low_query = set(query_tokens)
        for tag in chunk.tags:
            tag_tokens = set(self._tokenize(tag))
            if low_query.intersection(tag_tokens):
                tag_bonus += 0.5

        return overlap * chunk.priority + tag_bonus

    def retrieve(self, query: str, top_k: int = 6) -> List[str]:
        # 非向量版本地检索：token overlap + priority，课程项目足够稳定。
        query_tokens = self._tokenize(query)
        scored: List[Tuple[float, str]] = []
        for chunk in self.chunks:
            score = self._score_chunk(query_tokens, chunk)
            if score > 0:
                scored.append((score, chunk.text))

        scored.sort(key=lambda x: x[0], reverse=True)
        return [text for _, text in scored[:top_k] if text]
