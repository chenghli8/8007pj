import json
import argparse
import time
from pathlib import Path

from .benchmark_loader import load_items
from .config import ExperimentConfig
from .evaluation import aggregate, evaluate_one
from .models import BaselineTemplateGenerator
from .pipeline import VerificationPipeline
from .retrieval import SimpleDocRetriever


def _build_comparison(baseline: dict, verified: dict) -> dict:
    baseline_hr = 1.0 - baseline.get("TestPassRate", 0.0)
    verified_hr = 1.0 - verified.get("TestPassRate", 0.0)
    metrics = ["SR", "TestPassRate", "AP", "TPAP", "PP", "HD"]
    deltas = {k: verified.get(k, 0.0) - baseline.get(k, 0.0) for k in metrics}
    deltas["HR"] = verified_hr - baseline_hr
    return {
        "BaselineHR": baseline_hr,
        "VerifiedHR": verified_hr,
        "Delta": deltas,
    }


def _format_duration(seconds: float) -> str:
    seconds = max(0, int(round(seconds)))
    hours, remainder = divmod(seconds, 3600)
    minutes, secs = divmod(remainder, 60)
    if hours:
        return f"{hours}h {minutes}m {secs}s"
    if minutes:
        return f"{minutes}m {secs}s"
    return f"{secs}s"


def run_experiment(config: ExperimentConfig) -> dict:
    # 统一入口：可切换 MBPP / EvalPlus / APIBench。
    items = load_items(
        benchmark=config.benchmark,
        split=config.split,
        max_examples=config.max_examples,
        sample_fraction=config.sample_fraction,
        apibench_local_path=config.apibench_local_path,
        apibench_hf_dataset_name=config.apibench_hf_dataset_name,
        apibench_hf_config_name=config.apibench_hf_config_name,
    )

    # 检索模块从本地 API 知识库中取证据，避免模型随意编造参数。
    retriever = SimpleDocRetriever(config.kb_path)
    generator = BaselineTemplateGenerator()
    pipeline = VerificationPipeline(
        generator=generator,
        retriever=retriever,
        max_revision_rounds=config.max_revision_rounds,
    )

    baseline_scores = []
    verified_scores = []
    per_item = []
    total_items = len(items)
    started_at = time.perf_counter()

    for index, item in enumerate(items, start=1):
        out = pipeline.run_one(item)
        baseline_scores.append(evaluate_one(item, out.baseline.code))
        verified_scores.append(evaluate_one(item, out.verified.code))

        per_item.append(
            {
                "task_id": out.task_id,
                "prompt": out.prompt,
                "baseline_eval": out.baseline_eval,
                "verified_eval": out.verified_eval,
            }
        )

        elapsed = time.perf_counter() - started_at
        avg_per_item = elapsed / index
        remaining = avg_per_item * (total_items - index)
        print(
            f"[{index}/{total_items}] elapsed={_format_duration(elapsed)} "
            f"avg={_format_duration(avg_per_item)} eta={_format_duration(remaining)}",
            flush=True,
        )

    baseline_agg = aggregate(baseline_scores)
    verified_agg = aggregate(verified_scores)

    summary = {
        "config": vars(config),
        "baseline": baseline_agg,
        "verified": verified_agg,
        "comparison": _build_comparison(baseline_agg, verified_agg),
        "items": per_item,
    }
    return summary


def build_parser() -> argparse.ArgumentParser:
    # 命令行参数用于覆盖 config.py 里的默认值，方便快速试实验。
    parser = argparse.ArgumentParser(description="Run hallucination experiments on MBPP/EvalPlus/APIBench.")
    parser.add_argument("--benchmark", choices=["mbpp", "evalplus", "apibench"], default=ExperimentConfig.benchmark, help="Benchmark to run")
    parser.add_argument("--sample-fraction", type=float, default=ExperimentConfig.sample_fraction, help="Fraction of each benchmark to run, e.g. 0.1 for 10%")
    parser.add_argument("--split", default=ExperimentConfig.split, help="Dataset split, e.g. test")
    parser.add_argument("--max-examples", type=int, default=ExperimentConfig.max_examples, help="Maximum number of tasks to load as an upper bound")
    parser.add_argument("--max-revision-rounds", type=int, default=ExperimentConfig.max_revision_rounds, help="How many revision rounds to allow")
    parser.add_argument("--kb-path", type=Path, default=ExperimentConfig.kb_path, help="Path to local API knowledge base")
    parser.add_argument("--report-path", type=Path, default=ExperimentConfig.report_path, help="Where to write the final JSON report")
    parser.add_argument("--random-seed", type=int, default=ExperimentConfig.random_seed, help="Random seed for reproducibility")
    parser.add_argument("--apibench-local-path", type=Path, default=ExperimentConfig.apibench_local_path, help="Optional local APIBench file (.json or .jsonl)")
    parser.add_argument("--apibench-hf-dataset-name", default=ExperimentConfig.apibench_hf_dataset_name, help="APIBench dataset id on HuggingFace")
    parser.add_argument("--apibench-hf-config-name", default=ExperimentConfig.apibench_hf_config_name, help="APIBench dataset config name")
    return parser


def main() -> None:
    # 入口先读命令行参数，再覆盖默认配置。
    args = build_parser().parse_args()
    config = ExperimentConfig(
        benchmark=args.benchmark,
        sample_fraction=args.sample_fraction,
        split=args.split,
        max_examples=args.max_examples,
        max_revision_rounds=args.max_revision_rounds,
        random_seed=args.random_seed,
        kb_path=args.kb_path,
        report_path=args.report_path,
        apibench_local_path=args.apibench_local_path,
        apibench_hf_dataset_name=args.apibench_hf_dataset_name,
        apibench_hf_config_name=args.apibench_hf_config_name,
    )
    summary = run_experiment(config)

    output_dir = config.report_path.parent
    output_dir.mkdir(exist_ok=True)

    report_path = config.report_path
    report_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print("Saved report:", report_path)
    print("Baseline metrics:", summary["baseline"])
    print("Verified metrics:", summary["verified"])
    print("HR (Baseline):", summary["comparison"]["BaselineHR"])
    print("HR (Verified):", summary["comparison"]["VerifiedHR"])
    print("Delta (Verified - Baseline):", summary["comparison"]["Delta"])


if __name__ == "__main__":
    main()
