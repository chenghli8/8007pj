import ast
import re
from dataclasses import dataclass
from typing import List, Tuple

from .mbpp_loader import MBPPItem


@dataclass
class SampleScore:
    # 单道题的评测结果，便于后面做聚合统计。
    task_id: int
    syntax_ok: bool
    tests_passed: bool
    api_precision: float
    hallucination_density: float


def syntax_check(code: str) -> bool:
    # 只做语法层检查，快速判断代码能不能被 Python 解析。
    try:
        ast.parse(code)
        return True
    except SyntaxError:
        return False


def api_precision(code: str) -> float:
    """A simple heuristic for unsupported API usage in this student project.

    You can replace this by strict signature matching against official docs.
    """
    # 这里是启发式规则：只用于课程项目展示，不是严格的 API 语义验证。
    suspect_patterns = [
        r"to_sql_smart_upsert",
        r"upsert_key\\s*=",
        r"phantom_[a-zA-Z_]+",
    ]
    hits = sum(bool(re.search(p, code)) for p in suspect_patterns)
    total_api_calls = max(code.count("("), 1)
    invalid = min(hits, total_api_calls)
    valid = total_api_calls - invalid
    return max(valid / total_api_calls, 0.0)


def hallucination_density(code: str) -> float:
    # 用“可疑语句数 / 总行数”粗略衡量幻觉密度，便于论文里画图对比。
    lines = [ln for ln in code.splitlines() if ln.strip()]
    if not lines:
        return 0.0

    suspicious = 0
    for ln in lines:
        if "non-existent" in ln.lower() or "fake" in ln.lower() or "phantom" in ln.lower():
            suspicious += 1
        if "to_sql_smart_upsert" in ln or "upsert_key=" in ln:
            suspicious += 1

    return suspicious * 100.0 / len(lines)


def run_mbpp_tests(item: MBPPItem, generated_code: str) -> Tuple[bool, str]:
    # 直接执行生成代码和题目自带测试，用来模拟执行级验证。
    namespace = {}
    try:
        exec(generated_code, namespace, namespace)
        for test_snippet in item.test_list:
            exec(test_snippet, namespace, namespace)
        return True, "pass"
    except Exception as exc:  # noqa: BLE001
        return False, f"{type(exc).__name__}: {exc}"


def evaluate_one(item: MBPPItem, code: str) -> SampleScore:
    # 先测语法，再跑测试，最后计算 API 精度和幻觉密度。
    syntax_ok = syntax_check(code)
    passed, _ = run_mbpp_tests(item, code) if syntax_ok else (False, "syntax_error")

    return SampleScore(
        task_id=item.task_id,
        syntax_ok=syntax_ok,
        tests_passed=passed,
        api_precision=api_precision(code),
        hallucination_density=hallucination_density(code),
    )


def aggregate(scores: List[SampleScore]) -> dict:
    # 把单题结果汇总成实验级指标，方便写报告和画表格。
    n = max(len(scores), 1)
    return {
        "N": len(scores),
        "SR": sum(s.syntax_ok for s in scores) / n,
        "TestPassRate": sum(s.tests_passed for s in scores) / n,
        "AP": sum(s.api_precision for s in scores) / n,
        "HD": sum(s.hallucination_density for s in scores) / n,
    }
