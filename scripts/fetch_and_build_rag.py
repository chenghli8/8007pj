import argparse
import json
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import Dict, List
from urllib.error import URLError, HTTPError
from urllib.request import Request, urlopen


DEFAULT_SOURCES: List[Dict[str, object]] = [
    {"url": "https://docs.python.org/3/library/math.html", "tags": ["python", "math"]},
    {"url": "https://docs.python.org/3/library/re.html", "tags": ["python", "re"]},
    {"url": "https://docs.python.org/3/library/itertools.html", "tags": ["python", "itertools"]},
    {"url": "https://docs.python.org/3/library/collections.html", "tags": ["python", "collections"]},
    {"url": "https://docs.python.org/3/library/json.html", "tags": ["python", "json"]},
    {"url": "https://docs.python.org/3/library/datetime.html", "tags": ["python", "datetime"]},
    {"url": "https://docs.python.org/3/library/sqlite3.html", "tags": ["python", "sqlite3"]},
    {"url": "https://numpy.org/doc/stable/reference/generated/numpy.array.html", "tags": ["numpy", "array"]},
    {"url": "https://numpy.org/doc/stable/reference/generated/numpy.mean.html", "tags": ["numpy", "mean"]},
    {"url": "https://numpy.org/doc/stable/reference/generated/numpy.sum.html", "tags": ["numpy", "sum"]},
    {"url": "https://numpy.org/doc/stable/reference/generated/numpy.reshape.html", "tags": ["numpy", "reshape"]},
    {"url": "https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html", "tags": ["pandas", "read_csv"]},
    {"url": "https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.merge.html", "tags": ["pandas", "merge"]},
    {"url": "https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.groupby.html", "tags": ["pandas", "groupby"]},
    {"url": "https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.to_sql.html", "tags": ["pandas", "to_sql"]},
    {"url": "https://requests.readthedocs.io/en/latest/api/", "tags": ["requests", "http"]},
    {"url": "https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.plot.html", "tags": ["matplotlib", "plot"]},
    {"url": "https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.figure.html", "tags": ["matplotlib", "figure"]},
    {"url": "https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.show.html", "tags": ["matplotlib", "show"]},
    {"url": "https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html", "tags": ["sklearn", "train_test_split"]},
    {"url": "https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.StandardScaler.html", "tags": ["sklearn", "standardscaler"]},
    {"url": "https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html", "tags": ["sklearn", "logisticregression"]},
    {"url": "https://scikit-learn.org/stable/modules/generated/sklearn.metrics.accuracy_score.html", "tags": ["sklearn", "accuracy_score"]},
    {"url": "https://pytorch.org/docs/stable/generated/torch.tensor.html", "tags": ["torch", "tensor"]},
    {"url": "https://pytorch.org/docs/stable/generated/torch.nn.Linear.html", "tags": ["torch", "linear"]},
    {"url": "https://pytorch.org/docs/stable/generated/torch.nn.ReLU.html", "tags": ["torch", "relu"]},
    {"url": "https://www.tensorflow.org/api_docs/python/tf/keras/layers/Dense", "tags": ["tensorflow", "dense"]},
    {"url": "https://www.tensorflow.org/api_docs/python/tf/keras/Sequential", "tags": ["tensorflow", "sequential"]},
]


class _TextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._parts: List[str] = []
        self._skip_depth = 0

    def handle_starttag(self, tag: str, attrs):
        if tag in {"script", "style", "noscript"}:
            self._skip_depth += 1
        elif tag in {"p", "div", "section", "br", "li", "h1", "h2", "h3", "h4", "h5", "h6", "tr"}:
            self._parts.append("\n")

    def handle_endtag(self, tag: str):
        if tag in {"script", "style", "noscript"} and self._skip_depth > 0:
            self._skip_depth -= 1
        elif tag in {"p", "div", "section", "li", "h1", "h2", "h3", "h4", "h5", "h6", "tr"}:
            self._parts.append("\n")

    def handle_data(self, data: str):
        if self._skip_depth > 0:
            return
        text = data.strip()
        if text:
            self._parts.append(text)

    def text(self) -> str:
        joined = " ".join(self._parts)
        joined = re.sub(r"\n\s*\n+", "\n\n", joined)
        joined = re.sub(r"[ \t]+", " ", joined)
        return joined.strip()


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "doc"


def _fetch_html(url: str, timeout: int = 30) -> str:
    req = Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; local-rag-builder/1.0)",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        },
    )
    with urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="ignore")


def _extract_title(html: str) -> str:
    match = re.search(r"<title>(.*?)</title>", html, flags=re.I | re.S)
    if match:
        title = re.sub(r"\s+", " ", match.group(1)).strip()
        return title
    return "official-doc"


def _html_to_markdown(title: str, url: str, html: str) -> str:
    extractor = _TextExtractor()
    extractor.feed(html)
    body = extractor.text()

    lines = [
        f"# {title}",
        "",
        f"Source: {url}",
        "",
        body,
        "",
    ]
    return "\n".join(lines)


def _write_source_doc(output_dir: Path, url: str, title: str, markdown: str) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    file_path = output_dir / f"{_slug(title)}.md"
    file_path.write_text(markdown, encoding="utf-8")
    return file_path


def _run_builder(project_root: Path, inputs: List[Path], output: Path, metadata_output: Path, append: bool, dedupe: bool) -> None:
    cmd = [
        sys.executable,
        str(project_root / "scripts" / "build_rag_chunks.py"),
        "--inputs",
        *[str(p) for p in inputs],
        "--output",
        str(output),
        "--metadata-output",
        str(metadata_output),
        "--tags",
        "rag",
        "api",
        "official",
    ]
    if append:
        cmd.append("--append")
    if dedupe:
        cmd.append("--dedupe")

    subprocess.run(cmd, check=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Download official docs and rebuild local RAG chunks")
    parser.add_argument("--project-root", default=".", help="Project root path")
    parser.add_argument("--source-dir", default="data/rag/sources", help="Where downloaded markdown docs are stored")
    parser.add_argument("--output", default="data/rag/chunks.jsonl", help="RAG chunks output path")
    parser.add_argument("--metadata-output", default="data/rag/metadata.json", help="Metadata output path")
    parser.add_argument("--append", action="store_true", help="Append to existing chunks instead of overwrite")
    parser.add_argument("--dedupe", action="store_true", help="Dedupe chunks before writing")
    parser.add_argument("--source", action="append", default=[], help="Optional extra source URL (repeatable)")
    args = parser.parse_args()

    project_root = Path(args.project_root).resolve()
    source_dir = (project_root / args.source_dir).resolve()
    output_path = (project_root / args.output).resolve()
    metadata_output_path = (project_root / args.metadata_output).resolve()

    sources = list(DEFAULT_SOURCES)
    for extra_url in args.source:
        sources.append({"url": extra_url, "tags": ["official"]})

    local_docs: List[Path] = []
    manifest = []

    for item in sources:
        url = str(item["url"])
        tags = list(item.get("tags", []))

        try:
            html = _fetch_html(url)
        except (HTTPError, URLError, TimeoutError, ValueError) as exc:
            print(f"Skip {url}: {exc}")
            continue

        title = _extract_title(html)
        markdown = _html_to_markdown(title=title, url=url, html=html)
        file_path = _write_source_doc(source_dir, url, title, markdown)
        local_docs.append(file_path)
        manifest.append({"url": url, "title": title, "file": str(file_path), "tags": tags})
        print(f"Fetched {url} -> {file_path}")

    manifest_path = project_root / "data" / "rag" / "download_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")

    if not local_docs:
        print("No docs downloaded; nothing to build.")
        return

    _run_builder(
        project_root=project_root,
        inputs=local_docs,
        output=output_path,
        metadata_output=metadata_output_path,
        append=args.append,
        dedupe=args.dedupe,
    )

    print(f"Saved manifest to {manifest_path}")


if __name__ == "__main__":
    main()
