from dataclasses import dataclass
from typing import List

from .benchmark_loader import BenchmarkItem
from .evaluation import evaluate_one
from .models import CodeGenerator, GenerationResult
from .retrieval import SimpleDocRetriever


@dataclass
class PipelineOutput:
    # 保存一次实验里 baseline 和 verified 两条路径的输出与指标。
    task_id: int
    prompt: str
    baseline: GenerationResult
    verified: GenerationResult
    baseline_eval: dict
    verified_eval: dict


class VerificationPipeline:
    """Retrieve -> Resolve Conflict -> Generate -> Execute/Validate -> Revise."""

    def __init__(self, generator: CodeGenerator, retriever: SimpleDocRetriever, max_revision_rounds: int = 1):
        # generator 负责生成代码，retriever 负责提供证据，修订轮数控制迭代次数。
        self.generator = generator
        self.retriever = retriever
        self.max_revision_rounds = max_revision_rounds

    def _build_verified_prompt(self, prompt: str, evidence: List[str], failure_hint: str = "") -> str:
        # 将检索到的证据显式写入提示词，模拟“证据绑定”的生成方式。
        evidence_block = "\n".join(f"- {line}" for line in evidence)
        extra = f"\nPrevious failure: {failure_hint}" if failure_hint else ""
        return (
            "You must generate Python code faithful to documented APIs.\n"
            "Any non-trivial API argument must be supported by evidence.\n"
            f"Evidence:\n{evidence_block}\n"
            f"Task:\n{prompt}{extra}\n"
            "Output only runnable Python code."
        )

    def run_one(self, item: BenchmarkItem) -> PipelineOutput:
        # baseline 不加检索约束，用来对照验证导向流程的效果。
        baseline = self.generator.generate(item.prompt)
        baseline_score = evaluate_one(item, baseline.code)

        # verified 路径先检索，再把证据塞回提示词中。
        evidence = self.retriever.retrieve(item.prompt)
        verified_prompt = self._build_verified_prompt(item.prompt, evidence)
        verified = self.generator.generate(verified_prompt)
        verified_score = evaluate_one(item, verified.code)

        # 如果测试失败，就在有限轮数内继续修订。
        round_id = 0
        while not verified_score.tests_passed and round_id < self.max_revision_rounds:
            round_id += 1
            failure_hint = "Unit tests failed. Revise logic and keep API calls evidence-grounded."
            revised_prompt = self._build_verified_prompt(item.prompt, evidence, failure_hint=failure_hint)
            verified = self.generator.generate(revised_prompt)
            verified_score = evaluate_one(item, verified.code)

        return PipelineOutput(
            task_id=item.task_id,
            prompt=item.prompt,
            baseline=baseline,
            verified=verified,
            baseline_eval={
                "syntax_ok": baseline_score.syntax_ok,
                "tests_passed": baseline_score.tests_passed,
                "api_precision": baseline_score.api_precision,
                "third_party_api_precision": baseline_score.third_party_api_precision,
                "param_precision": baseline_score.param_precision,
                "hallucination_density": baseline_score.hallucination_density,
                "failure_type": baseline_score.failure_type,
                "failure_message": baseline_score.failure_message,
            },
            verified_eval={
                "syntax_ok": verified_score.syntax_ok,
                "tests_passed": verified_score.tests_passed,
                "api_precision": verified_score.api_precision,
                "third_party_api_precision": verified_score.third_party_api_precision,
                "param_precision": verified_score.param_precision,
                "hallucination_density": verified_score.hallucination_density,
                "failure_type": verified_score.failure_type,
                "failure_message": verified_score.failure_message,
            },
        )
