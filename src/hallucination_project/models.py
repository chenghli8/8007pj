from dataclasses import dataclass
from typing import Protocol


@dataclass
class GenerationResult:
    # 生成的代码和对应解释，后续如果接真实模型可以一起返回。
    code: str
    rationale: str


class CodeGenerator(Protocol):
    # 所有生成器都统一成这个接口，方便替换不同模型实现。
    def generate(self, prompt: str) -> GenerationResult:
        ...


class BaselineTemplateGenerator:
    """A deterministic placeholder generator for reproducible student experiments.

    Replace this class with calls to your own LLM API for real experiments.
    """

    def generate(self, prompt: str) -> GenerationResult:
        # 这里故意返回最小模板，方便你之后替换为真实模型输出。
        code = (
            "def solution(*args, **kwargs):\n"
            "    # TODO: replace template with model output\n"
            "    return None\n"
        )
        return GenerationResult(
            code=code,
            rationale="Template baseline output (no retrieval, no verification).",
        )
