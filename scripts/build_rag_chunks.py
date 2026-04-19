import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Iterable, List, Tuple


def _tokenize(text: str) -> List[str]:
    return [t for t in re.split(r"[^a-zA-Z0-9_\.]+", text.lower()) if t]


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "chunk"


def _read_text(path: Path) -> List[str]:
    return path.read_text(encoding="utf-8", errors="ignore").splitlines()


def _extract_sections(lines: List[str]) -> List[Tuple[str, List[str]]]:
    """Split markdown-like text into sections by headings.

    Returns list of (section_title, lines).
    """
    sections: List[Tuple[str, List[str]]] = []
    cur_title = "general"
    cur_lines: List[str] = []

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("#"):
            if cur_lines:
                sections.append((cur_title, cur_lines))
                cur_lines = []
            cur_title = stripped.lstrip("#").strip() or "general"
            continue
        cur_lines.append(line)

    if cur_lines:
        sections.append((cur_title, cur_lines))
    return sections


def _paragraphs(lines: Iterable[str]) -> List[str]:
    blocks: List[str] = []
    buf: List[str] = []
    for line in lines:
        s = line.strip()
        if not s:
            if buf:
                blocks.append(" ".join(buf).strip())
                buf = []
            continue
        buf.append(s)
    if buf:
        blocks.append(" ".join(buf).strip())
    return blocks


def _priority(text: str) -> float:
    lower = text.lower()
    p = 1.0
    if "signature" in lower or "parameters" in lower:
        p += 0.3
    if "anti-hallucination" in lower or "does not" in lower or "no built-in" in lower:
        p += 0.4
    if "example" in lower:
        p += 0.1
    return round(p, 2)


def build_chunks(input_paths: List[Path], extra_tags: List[str]) -> List[dict]:
    records: List[dict] = []

    for path in input_paths:
        if not path.exists() or path.is_dir():
            continue

        lines = _read_text(path)
        sections = _extract_sections(lines)

        for sec_title, sec_lines in sections:
            paragraphs = _paragraphs(sec_lines)
            for idx, para in enumerate(paragraphs):
                if len(para) < 20:
                    continue

                sec_tokens = _tokenize(sec_title)
                tags = sorted(set(extra_tags + sec_tokens[:6]))
                rid_raw = f"{path.name}:{sec_title}:{idx}:{para[:80]}"
                rid = hashlib.sha1(rid_raw.encode("utf-8")).hexdigest()[:12]

                records.append(
                    {
                        "id": f"{_slug(path.stem)}-{rid}",
                        "source": str(path.as_posix()),
                        "tags": tags,
                        "priority": _priority(para),
                        "text": para,
                    }
                )

    return records


def read_jsonl(path: Path) -> List[dict]:
    if not path.exists():
        return []
    rows: List[dict] = []
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return rows


def dedupe_records(records: List[dict]) -> List[dict]:
    # 双重去重：先按 id，再按 text hash，避免重复 chunk 污染检索结果。
    seen_id: Dict[str, dict] = {}
    seen_text = set()

    for rec in records:
        rid = str(rec.get("id", "")).strip()
        text = str(rec.get("text", "")).strip()
        if not text:
            continue
        text_sig = hashlib.sha1(text.encode("utf-8")).hexdigest()
        if text_sig in seen_text:
            continue

        if rid and rid in seen_id:
            # 若 id 冲突，保留 priority 更高的版本。
            old = seen_id[rid]
            if float(rec.get("priority", 1.0)) > float(old.get("priority", 1.0)):
                seen_id[rid] = rec
            continue

        if rid:
            seen_id[rid] = rec
        else:
            # 没有 id 的记录补一个稳定 id。
            rec["id"] = f"chunk-{text_sig[:12]}"
            seen_id[rec["id"]] = rec
        seen_text.add(text_sig)

    return list(seen_id.values())


def write_jsonl(path: Path, records: List[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for rec in records:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")


def write_metadata(path: Path, inputs: List[Path], count: int, append: bool, dedupe: bool) -> None:
    meta = {
        "name": "local-rag-kb",
        "version": "0.3.0",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "inputs": [p.as_posix() for p in inputs],
        "chunk_count": count,
        "mode": {"append": append, "dedupe": dedupe},
        "generator": "scripts/build_rag_chunks.py",
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build local RAG chunks from markdown/txt docs")
    parser.add_argument(
        "--inputs",
        nargs="+",
        default=["docs/api_knowledge_base.md"],
        help="Input markdown/txt files",
    )
    parser.add_argument(
        "--output",
        default="data/rag/chunks.jsonl",
        help="Output chunks jsonl path",
    )
    parser.add_argument(
        "--metadata-output",
        default="data/rag/metadata.json",
        help="Output metadata json path",
    )
    parser.add_argument(
        "--tags",
        nargs="*",
        default=["rag", "api"],
        help="Extra tags for all chunks",
    )
    parser.add_argument(
        "--append",
        action="store_true",
        help="Append new chunks to existing output instead of overwrite",
    )
    parser.add_argument(
        "--dedupe",
        action="store_true",
        help="Dedupe chunks by id/text before writing",
    )
    args = parser.parse_args()

    input_paths = [Path(p) for p in args.inputs]
    new_records = build_chunks(input_paths=input_paths, extra_tags=[t.lower() for t in args.tags])

    output_path = Path(args.output)
    if args.append:
        existing = read_jsonl(output_path)
        records = existing + new_records
    else:
        records = new_records

    if args.dedupe:
        records = dedupe_records(records)

    write_jsonl(output_path, records)
    write_metadata(Path(args.metadata_output), input_paths, len(records), append=args.append, dedupe=args.dedupe)

    print(f"Wrote {len(records)} chunks to {output_path}")
    print(f"Wrote metadata to {args.metadata_output}")


if __name__ == "__main__":
    main()
