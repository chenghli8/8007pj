# Midterm 8007 Student Project (MBPP)

This project implements a student-friendly experimental scaffold based on `midterm8007.pdf`.

## 需要配置什么

如果你只是想先跑通项目，默认配置已经够用。真正需要改的地方主要有这几个：

- [src/hallucination_project/config.py](src/hallucination_project/config.py)：控制 MBPP 切分、题目数量、修订轮数、知识库路径和结果路径。
- [src/hallucination_project/models.py](src/hallucination_project/models.py)：把 `BaselineTemplateGenerator` 换成你的真实模型调用。
- [docs/api_knowledge_base.md](docs/api_knowledge_base.md)：放你想让检索模块参考的 API 文档摘要。
- [src/hallucination_project/main.py](src/hallucination_project/main.py)：如果你要接本地模型、API 密钥或不同输出格式，在这里初始化。

你也可以直接通过命令行覆盖默认值，不必改代码：

```bash
python run.py --split test --max-examples 20 --max-revision-rounds 2 --report-path results/custom_report.json
```

Goal:
- Reproduce the core idea: larger/fluent outputs can hide deeper hallucinations.
- Compare a baseline generation path against a verification-oriented path.
- Use MBPP (Mostly Basic Python Problems, Google) as the test set.

Implemented pipeline (from Step 2 in proposal):
1. Retrieve evidence from lightweight API documentation.
2. Resolve conflict by preferring evidence-grounded constraints.
3. Generate code under evidence-bound instructions.
4. Execute MBPP unit tests for validation.
5. Revise once if tests fail.

## Project layout

- `src/hallucination_project/mbpp_loader.py`: MBPP loading from HuggingFace `datasets`.
- `src/hallucination_project/pipeline.py`: verification-oriented pipeline.
- `src/hallucination_project/evaluation.py`: metrics and execution checks.
- `src/hallucination_project/models.py`: pluggable code generator interface.
- `docs/api_knowledge_base.md`: minimal evidence corpus for retrieval.
- `run.py`: entrypoint.

## Metrics

- `SR` (Syntax Pass Rate): proportion of syntactically valid outputs.
- `AP` (API Precision): heuristic ratio of valid API usage.
- `HD` (Hallucination Density): suspicious claims per 100 lines.
- `TestPassRate`: MBPP test pass proportion.

## How to run

```bash
pip install -r requirements.txt
$env:PYTHONPATH="src"
python run.py
```

After running, results are saved to:
- `results/mbpp_report.json`

## How to plug in a real model

Replace `BaselineTemplateGenerator` in `src/hallucination_project/models.py` with your API client.
Keep the `CodeGenerator.generate(prompt) -> GenerationResult` contract.

Then update `src/hallucination_project/main.py` to instantiate your generator.

## Suggested next experiments

- Compare two model scales (e.g., 8B vs 70B+) with identical prompts.
- Extend `docs/api_knowledge_base.md` to real package docs and version tags.
- Replace heuristic API checks with strict signature matching.
