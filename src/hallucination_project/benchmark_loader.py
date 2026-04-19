import json
import math
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional

from datasets import load_dataset


@dataclass
class BenchmarkItem:
    # 统一的数据样本结构，兼容 MBPP / EvalPlus / APIBench。
    task_id: str
    prompt: str
    test_list: List[str]
    reference_code: str
    benchmark: str
    expected_modules: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)


def _parse_apibench_record(record: Dict[str, Any], idx: int) -> BenchmarkItem:
    prompt = record.get("prompt") or record.get("question") or record.get("instruction") or ""
    tests = record.get("test_list") or record.get("tests") or record.get("unit_tests") or []
    if isinstance(tests, str):
        tests = [tests]

    expected_modules = record.get("expected_modules") or record.get("api_modules") or []
    if isinstance(expected_modules, str):
        expected_modules = [expected_modules]

    return BenchmarkItem(
        task_id=str(record.get("task_id", idx)),
        prompt=prompt,
        test_list=list(tests),
        reference_code=record.get("reference_code") or record.get("canonical_solution") or record.get("answer") or "",
        benchmark="apibench",
        expected_modules=[m.strip() for m in expected_modules if str(m).strip()],
        metadata={"source": record.get("source", "local_or_hf")},
    )


def _compute_limit(total: int, sample_fraction: float, max_examples: int) -> int:
    fraction_limit = max(1, int(math.ceil(total * sample_fraction)))
    return min(max_examples, fraction_limit, total)


def load_mbpp(split: str = "test", max_examples: int = 50, sample_fraction: float = 0.1) -> List[BenchmarkItem]:
    # 从 HuggingFace 直接加载 MBPP。
    dataset = load_dataset("mbpp", "sanitized", split=split)
    items: List[BenchmarkItem] = []
    limit = _compute_limit(len(dataset), sample_fraction, max_examples)

    for row in dataset.select(range(limit)):
        items.append(
            BenchmarkItem(
                task_id=str(row["task_id"]),
                prompt=row["prompt"],
                test_list=list(row["test_list"]),
                reference_code=row["code"],
                benchmark="mbpp",
                expected_modules=[],
            )
        )
    return items


def load_evalplus(max_examples: int = 50, sample_fraction: float = 0.1) -> List[BenchmarkItem]:
    """Load EvalPlus HumanEval+ and adapt to this project's test-list format.

    For each task, we build assert tests from base_input using canonical_solution.
    """
    try:
        from evalplus.data import get_human_eval_plus
    except ImportError as exc:
        raise RuntimeError("EvalPlus is not installed. Please run: pip install evalplus") from exc

    problems = get_human_eval_plus()
    items: List[BenchmarkItem] = []
    total = len(problems)
    limit = _compute_limit(total, sample_fraction, max_examples)

    for idx, (task_id, problem) in enumerate(problems.items()):
        if idx >= limit:
            break

        entry_point = problem.get("entry_point", "solution")
        prompt = problem.get("prompt", "")
        reference_code = problem.get("canonical_solution", "")

        base_inputs = list(problem.get("base_input", []))
        test_list: List[str] = []
        if reference_code and base_inputs:
            # 用官方解算出期望值，生成可执行 assert。
            reference_ns: Dict[str, Any] = {}
            exec(reference_code, reference_ns, reference_ns)
            ref_func = reference_ns[entry_point]
            for args in base_inputs[:8]:
                if not isinstance(args, (list, tuple)):
                    args = (args,)
                expected = ref_func(*args)
                test_list.append(f"assert {entry_point}(*{repr(tuple(args))}) == {repr(expected)}")

        items.append(
            BenchmarkItem(
                task_id=str(task_id),
                prompt=prompt,
                test_list=test_list,
                reference_code=reference_code,
                benchmark="evalplus",
                expected_modules=[],
                metadata={"entry_point": entry_point},
            )
        )

    return items


def load_apibench(
    split: str = "test",
    max_examples: int = 50,
    sample_fraction: float = 0.1,
    local_path: Optional[Path] = None,
    hf_dataset_name: str = "APIBench/APIBench",
    hf_config_name: Optional[str] = None,
) -> List[BenchmarkItem]:
    """Load APIBench with flexible adapters.

    Priority:
    1) local JSON/JSONL path
    2) HuggingFace dataset
    """
    items: List[BenchmarkItem] = []

    if local_path is not None and local_path.exists():
        rows: List[Dict[str, Any]] = []
        if local_path.suffix.lower() == ".jsonl":
            for line in local_path.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if line:
                    rows.append(json.loads(line))
        else:
            data = json.loads(local_path.read_text(encoding="utf-8"))
            if isinstance(data, list):
                rows = data
            elif isinstance(data, dict) and "data" in data and isinstance(data["data"], list):
                rows = data["data"]

        limit = _compute_limit(len(rows), sample_fraction, max_examples)
        for idx, row in enumerate(rows[:limit]):
            items.append(_parse_apibench_record(row, idx))
        return items

    dataset = load_dataset(hf_dataset_name, hf_config_name, split=split)
    limit = _compute_limit(len(dataset), sample_fraction, max_examples)
    for idx, row in enumerate(dataset.select(range(limit))):
        items.append(_parse_apibench_record(dict(row), idx))
    return items


def load_items(
    benchmark: str,
    split: str,
    max_examples: int,
    sample_fraction: float = 0.1,
    apibench_local_path: Optional[Path] = None,
    apibench_hf_dataset_name: str = "APIBench/APIBench",
    apibench_hf_config_name: Optional[str] = None,
) -> List[BenchmarkItem]:
    benchmark = benchmark.lower()
    if benchmark == "mbpp":
        return load_mbpp(split=split, max_examples=max_examples, sample_fraction=sample_fraction)
    if benchmark == "evalplus":
        return load_evalplus(max_examples=max_examples, sample_fraction=sample_fraction)
    if benchmark == "apibench":
        return load_apibench(
            split=split,
            max_examples=max_examples,
            sample_fraction=sample_fraction,
            local_path=apibench_local_path,
            hf_dataset_name=apibench_hf_dataset_name,
            hf_config_name=apibench_hf_config_name,
        )

    raise ValueError(f"Unsupported benchmark: {benchmark}. Use one of: mbpp, evalplus, apibench")
