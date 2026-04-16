from dataclasses import dataclass
from pathlib import Path


@dataclass
class ExperimentConfig:
    # MBPP 数据集切分，通常用 test 做课程实验。
    split: str = "test"
    # 最多读取多少道题，防止实验过慢。
    max_examples: int = 50
    # 失败后最多修订几轮，0 表示不修订。
    max_revision_rounds: int = 1
    # 固定随机种子，便于复现实验。
    random_seed: int = 42
    # 本地知识库路径，检索模块会从这里读取 API 说明。
    kb_path: Path = Path("docs/api_knowledge_base.md")
    # 结果保存位置。
    report_path: Path = Path("results/mbpp_report.json")
