import json
import argparse
from pathlib import Path

from .config import ExperimentConfig
from .evaluation import aggregate, evaluate_one
from .mbpp_loader import load_mbpp
from .models import BaselineTemplateGenerator
from .pipeline import VerificationPipeline
from .retrieval import SimpleDocRetriever


def run_experiment(config: ExperimentConfig) -> dict:
    # 这里读取 MBPP 数据集；如果你想改题量或切分，直接改 config。
    items = load_mbpp(split=config.split, max_examples=config.max_examples)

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

    for item in items:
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

    summary = {
        "config": vars(config),
        "baseline": aggregate(baseline_scores),
        "verified": aggregate(verified_scores),
        "items": per_item,
    }
    return summary


def build_parser() -> argparse.ArgumentParser:
    # 命令行参数用于覆盖 config.py 里的默认值，方便快速试实验。
    parser = argparse.ArgumentParser(description="Run MBPP hallucination experiments.")
    parser.add_argument("--split", default=ExperimentConfig.split, help="MBPP split, e.g. test")
    parser.add_argument("--max-examples", type=int, default=ExperimentConfig.max_examples, help="Maximum number of MBPP tasks to load")
    parser.add_argument("--max-revision-rounds", type=int, default=ExperimentConfig.max_revision_rounds, help="How many revision rounds to allow")
    parser.add_argument("--kb-path", type=Path, default=ExperimentConfig.kb_path, help="Path to local API knowledge base")
    parser.add_argument("--report-path", type=Path, default=ExperimentConfig.report_path, help="Where to write the final JSON report")
    parser.add_argument("--random-seed", type=int, default=ExperimentConfig.random_seed, help="Random seed for reproducibility")
    return parser


def main() -> None:
    # 入口先读命令行参数，再覆盖默认配置。
    args = build_parser().parse_args()
    config = ExperimentConfig(
        split=args.split,
        max_examples=args.max_examples,
        max_revision_rounds=args.max_revision_rounds,
        random_seed=args.random_seed,
        kb_path=args.kb_path,
        report_path=args.report_path,
    )
    summary = run_experiment(config)

    output_dir = config.report_path.parent
    output_dir.mkdir(exist_ok=True)

    report_path = config.report_path
    report_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print("Saved report:", report_path)
    print("Baseline metrics:", summary["baseline"])
    print("Verified metrics:", summary["verified"])


if __name__ == "__main__":
    main()
