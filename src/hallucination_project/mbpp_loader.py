from dataclasses import dataclass
from typing import List

from datasets import load_dataset


@dataclass
class MBPPItem:
    task_id: int
    prompt: str
    test_list: List[str]
    reference_code: str


def load_mbpp(split: str = "test", max_examples: int = 50) -> List[MBPPItem]:
    # 从 HuggingFace 直接加载 MBPP，避免你手动下载和整理数据。
    dataset = load_dataset("mbpp", "sanitized", split=split)
    items: List[MBPPItem] = []

    for row in dataset.select(range(min(max_examples, len(dataset)))):
        items.append(
            MBPPItem(
                task_id=int(row["task_id"]),
                prompt=row["prompt"],
                test_list=list(row["test_list"]),
                reference_code=row["code"],
            )
        )
    return items
