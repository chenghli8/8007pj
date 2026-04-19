from dataclasses import dataclass
from pathlib import Path


@dataclass
class ExperimentConfig:
    # 评测基准：mbpp / evalplus / apibench。
    benchmark: str = "mbpp"
    # 抽样比例：0.1 表示每个测试集只跑 10%。
    sample_fraction: float = 0.1
    # MBPP 数据集切分，通常用 test 做课程实验。
    split: str = "test"
    # 最多读取多少道题，防止实验过慢；默认给足够大的上限，避免影响 10% 抽样。
    max_examples: int = 100000
    # 失败后最多修订几轮，0 表示不修订。
    max_revision_rounds: int = 1
    # 固定随机种子，便于复现实验。
    random_seed: int = 42
    # 本地知识库路径，默认使用结构化 RAG chunks。
    kb_path: Path = Path("data/rag/chunks.jsonl")
    # 结果保存位置。
    report_path: Path = Path("results/mbpp_report.json")
    # APIBench 本地数据路径（json/jsonl），可选。
    apibench_local_path: Path | None = None
    # APIBench 的 HuggingFace 数据集名称与配置。
    apibench_hf_dataset_name: str = "APIBench/APIBench"
    apibench_hf_config_name: str | None = None
