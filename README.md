# Midterm 8007 Student Project (MBPP / EvalPlus / APIBench)

This project implements a student-friendly experimental scaffold based on `midterm8007.pdf`.

## 需要配置什么

如果你只是想先跑通项目，默认配置已经够用。真正需要改的地方主要有这几个：

- [src/hallucination_project/config.py](src/hallucination_project/config.py)：控制 benchmark、题目数量、修订轮数、知识库路径和结果路径。
- [src/hallucination_project/models.py](src/hallucination_project/models.py)：把 `BaselineTemplateGenerator` 换成你的真实模型调用。
- [data/rag/chunks.jsonl](data/rag/chunks.jsonl)：结构化本地 RAG 知识片段（默认使用）。
- [data/rag/metadata.json](data/rag/metadata.json)：RAG 来源与版本说明。
- [docs/api_knowledge_base.md](docs/api_knowledge_base.md)：可选 markdown 版知识库（检索器仍兼容）。
- [src/hallucination_project/main.py](src/hallucination_project/main.py)：如果你要接本地模型、API 密钥或不同输出格式，在这里初始化。
- APIBench 适配：可通过 `--apibench-local-path` 指向本地 `.json/.jsonl`，或通过 HF 数据集名加载。
- 统一抽样：用 `--sample-fraction 0.1` 表示每个基准只跑 10%。

你也可以直接通过命令行覆盖默认值，不必改代码：

```bash
python run.py --benchmark mbpp --split test --max-examples 20 --max-revision-rounds 2 --report-path results/mbpp_report.json
python run.py --benchmark evalplus --max-examples 30 --report-path results/evalplus_report.json
python run.py --benchmark apibench --apibench-local-path data/apibench.jsonl --max-examples 50 --report-path results/apibench_report.json
python run.py --benchmark apibench --kb-path data/rag/chunks.jsonl --apibench-local-path data/apibench.jsonl --max-examples 50
python run.py --benchmark mbpp --sample-fraction 0.1
python run.py --benchmark evalplus --sample-fraction 0.1
python run.py --benchmark apibench --sample-fraction 0.1 --apibench-local-path data/apibench.jsonl
```

Goal:
- Reproduce the core idea: larger/fluent outputs can hide deeper hallucinations.
- Compare a baseline generation path against a verification-oriented path.
- Use MBPP / EvalPlus / APIBench as test sets.

Implemented pipeline (from Step 2 in proposal):
1. Retrieve evidence from lightweight API documentation.
2. Resolve conflict by preferring evidence-grounded constraints.
3. Generate code under evidence-bound instructions.
4. Execute benchmark unit tests for validation.
5. Revise once if tests fail.

## Project layout

- `src/hallucination_project/benchmark_loader.py`: unified loading for MBPP / EvalPlus / APIBench.
- `src/hallucination_project/pipeline.py`: verification-oriented pipeline.
- `src/hallucination_project/evaluation.py`: metrics and execution checks.
- `src/hallucination_project/models.py`: pluggable code generator interface.
- `data/rag/chunks.jsonl`: structured local RAG chunks used by default retriever.
- `data/rag/metadata.json`: source/version metadata for local RAG.
- `docs/api_knowledge_base.md`: fallback markdown corpus for retrieval.
- `run.py`: entrypoint.

## Metrics

- `SR` (Syntax Pass Rate): proportion of syntactically valid outputs.
- `AP` (API Precision): heuristic ratio of valid API usage.
- `TPAP` (Third-Party API Precision): precision over non-stdlib imports versus expected modules.
- `PP` (Parameter Precision): precision of keyword parameters on known third-party APIs.
- `HD` (Hallucination Density): suspicious claims per 100 lines.
- `TestPassRate`: MBPP test pass proportion.
- `HR` (Hallucination Rate, code proxy): `1 - TestPassRate`.

The report also includes:
- `comparison.BaselineHR` and `comparison.VerifiedHR`
- `comparison.Delta` for SR/TestPassRate/AP/TPAP/PP/HD/HR
- `baseline.FailureBuckets` / `verified.FailureBuckets` for error-type distribution (e.g., `SyntaxError`, `ImportError`, `AssertionError`)

## How to run

```bash
pip install -r requirements.txt
$env:PYTHONPATH="src"
python run.py
```

## Build / Refresh Local RAG

Use the local script to rebuild structured chunks from your own docs:

```bash
python scripts/build_rag_chunks.py --inputs docs/api_knowledge_base.md --output data/rag/chunks.jsonl --metadata-output data/rag/metadata.json
```

You can pass multiple input files:

```bash
python scripts/build_rag_chunks.py --inputs docs/api_knowledge_base.md docs/extra_api_notes.md --tags rag api pandas numpy
```

Incremental update and dedupe:

```bash
python scripts/build_rag_chunks.py --inputs docs/new_api_notes.md --append --dedupe
```

Download official docs and build the local RAG library in one step:

```bash
python scripts/fetch_and_build_rag.py --append --dedupe
```

After running, results are saved to:
- `results/mbpp_report.json`

## Submission Notes

Before submitting the project, keep the following files in the repository:

- `src/hallucination_project/` source code
- `scripts/` utility scripts for RAG building
- `data/rag/` local RAG chunks, metadata, and download manifest
- `docs/api_knowledge_base.md` fallback markdown knowledge base
- `requirements.txt`
- `README.md`

Recommended submission run mode:

```bash
$env:PYTHONPATH="src"
python run.py --benchmark mbpp --sample-fraction 0.1
python run.py --benchmark evalplus --sample-fraction 0.1
python run.py --benchmark apibench --sample-fraction 0.1 --apibench-local-path data/apibench.jsonl
```

What gets generated during a run:

- `results/<name>_report.json`: experiment summary, metrics, HR, deltas, and failure buckets
- `data/rag/chunks.jsonl`: structured local RAG chunks
- `data/rag/metadata.json`: RAG metadata
- `data/rag/download_manifest.json`: downloaded doc manifest

If you want a cleaner hand-in, you can keep the generated `data/rag/` files and delete only temporary reports under `results/`.

## How to plug in a real model

Replace `BaselineTemplateGenerator` in `src/hallucination_project/models.py` with your API client.
Keep the `CodeGenerator.generate(prompt) -> GenerationResult` contract.

Then update `src/hallucination_project/main.py` to instantiate your generator.

## Suggested next experiments

- Compare two model scales (e.g., 8B vs 70B+) with identical prompts.
- Extend `docs/api_knowledge_base.md` to real package docs and version tags.
- Replace heuristic API checks with strict signature matching.
