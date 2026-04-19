import ast
import re
from dataclasses import dataclass
from typing import Dict, List, Optional, Set, Tuple

from .benchmark_loader import BenchmarkItem


def _stdlib_modules() -> Set[str]:
    # Python 3.10+ 可直接拿到标准库模块名集合。
    names = getattr(__import__("sys"), "stdlib_module_names", set())
    return set(names)


STDLIB_MODULES = _stdlib_modules()


@dataclass
class SampleScore:
    # 单道题的评测结果，便于后面做聚合统计。
    task_id: int
    syntax_ok: bool
    tests_passed: bool
    api_precision: float
    third_party_api_precision: float
    param_precision: float
    hallucination_density: float
    failure_type: str
    failure_message: str


KNOWN_API_ALLOWED_KWARGS: Dict[str, Set[str]] = {
    "pandas.read_csv": {
        "filepath_or_buffer",
        "sep",
        "header",
        "names",
        "index_col",
        "usecols",
        "dtype",
        "engine",
        "encoding",
    },
    "pandas.DataFrame.merge": {
        "right",
        "how",
        "on",
        "left_on",
        "right_on",
        "sort",
        "suffixes",
        "copy",
        "indicator",
        "validate",
    },
    "pandas.DataFrame.groupby": {
        "by",
        "axis",
        "level",
        "as_index",
        "sort",
        "group_keys",
        "observed",
        "dropna",
    },
    "pandas.DataFrame.to_sql": {
        "name",
        "con",
        "schema",
        "if_exists",
        "index",
        "index_label",
        "chunksize",
        "dtype",
        "method",
    },
    "numpy.array": {"object", "dtype", "copy", "order", "subok", "ndmin", "like"},
    "numpy.mean": {"a", "axis", "dtype", "out", "keepdims", "where"},
    "numpy.sum": {"a", "axis", "dtype", "out", "keepdims", "initial", "where"},
    "requests.get": {"url", "params", "headers", "timeout", "auth", "verify", "stream", "proxies"},
    "requests.post": {"url", "data", "json", "headers", "timeout", "auth", "verify", "files"},
    "matplotlib.pyplot.plot": {"label", "color", "linestyle", "marker", "linewidth"},
    "matplotlib.pyplot.figure": {"figsize", "dpi"},
}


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


def extract_imported_modules(code: str) -> Set[str]:
    modules: Set[str] = set()
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return modules

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                modules.add(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom) and node.module:
            modules.add(node.module.split(".")[0])
    return modules


def third_party_api_precision(item: BenchmarkItem, code: str) -> float:
    # 用于检测第三方 API 幻觉：出现了未期望模块则扣分。
    imported = extract_imported_modules(code)
    third_party = {m for m in imported if m not in STDLIB_MODULES}

    expected = {m.strip() for m in item.expected_modules if m.strip()}
    if not third_party:
        return 1.0 if not expected else 0.0
    if not expected:
        return 0.0

    valid = sum(1 for m in third_party if m in expected)
    return valid / max(len(third_party), 1)


def _extract_import_aliases(tree: ast.AST) -> Dict[str, str]:
    aliases: Dict[str, str] = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                as_name = alias.asname or alias.name.split(".")[0]
                aliases[as_name] = alias.name
        elif isinstance(node, ast.ImportFrom) and node.module:
            base = node.module
            for alias in node.names:
                as_name = alias.asname or alias.name
                aliases[as_name] = f"{base}.{alias.name}"
    return aliases


def _resolve_full_call_name(func_node: ast.AST, aliases: Dict[str, str]) -> Optional[str]:
    if isinstance(func_node, ast.Name):
        name = func_node.id
        return aliases.get(name, name)

    if isinstance(func_node, ast.Attribute):
        chain: List[str] = []
        cur: Optional[ast.AST] = func_node
        while isinstance(cur, ast.Attribute):
            chain.append(cur.attr)
            cur = cur.value
        if isinstance(cur, ast.Name):
            chain.append(cur.id)
            chain.reverse()
            if chain:
                first = chain[0]
                if first in aliases:
                    chain[0] = aliases[first]
                return ".".join(chain)
    return None


def _normalize_api_name(full_name: str) -> Optional[str]:
    # 归一化到知识库维度，避免把变量名当作模块名。
    if full_name.startswith("pandas."):
        if full_name.endswith(".read_csv"):
            return "pandas.read_csv"
        if full_name.endswith(".merge"):
            return "pandas.DataFrame.merge"
        if full_name.endswith(".groupby"):
            return "pandas.DataFrame.groupby"
        if full_name.endswith(".to_sql"):
            return "pandas.DataFrame.to_sql"
    if full_name.startswith("numpy."):
        if full_name.endswith(".array"):
            return "numpy.array"
        if full_name.endswith(".mean"):
            return "numpy.mean"
        if full_name.endswith(".sum"):
            return "numpy.sum"
    if full_name.startswith("requests."):
        if full_name.endswith(".get"):
            return "requests.get"
        if full_name.endswith(".post"):
            return "requests.post"
    if full_name.startswith("matplotlib.pyplot."):
        if full_name.endswith(".plot"):
            return "matplotlib.pyplot.plot"
        if full_name.endswith(".figure"):
            return "matplotlib.pyplot.figure"
    return None


def param_precision(item: BenchmarkItem, code: str) -> float:
    # 参数级校验：检查已知 API 的关键字参数是否在允许签名集合中。
    if item.benchmark not in {"evalplus", "apibench"}:
        return 1.0

    try:
        tree = ast.parse(code)
    except SyntaxError:
        return 0.0

    aliases = _extract_import_aliases(tree)
    total_checked = 0
    valid_checked = 0

    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        full_name = _resolve_full_call_name(node.func, aliases)
        if not full_name:
            continue

        normalized = _normalize_api_name(full_name)
        if not normalized:
            continue
        allowed = KNOWN_API_ALLOWED_KWARGS.get(normalized)
        if not allowed:
            continue

        kw_names = [kw.arg for kw in node.keywords if kw.arg is not None]
        if not kw_names:
            continue

        for kw in kw_names:
            total_checked += 1
            if kw in allowed:
                valid_checked += 1

    if total_checked == 0:
        return 1.0
    return valid_checked / total_checked


def run_item_tests(item: BenchmarkItem, generated_code: str) -> Tuple[bool, str, str]:
    # 直接执行生成代码和题目自带测试，用来模拟执行级验证。
    namespace = {}
    try:
        exec(generated_code, namespace, namespace)
        for test_snippet in item.test_list:
            exec(test_snippet, namespace, namespace)
        return True, "pass", "pass"
    except Exception as exc:  # noqa: BLE001
        return False, type(exc).__name__, f"{type(exc).__name__}: {exc}"


def evaluate_one(item: BenchmarkItem, code: str) -> SampleScore:
    # 先测语法，再跑测试，最后计算 API 精度和幻觉密度。
    syntax_ok = syntax_check(code)
    if syntax_ok:
        passed, failure_type, failure_message = run_item_tests(item, code)
    else:
        passed, failure_type, failure_message = (False, "SyntaxError", "syntax_error")

    return SampleScore(
        task_id=item.task_id,
        syntax_ok=syntax_ok,
        tests_passed=passed,
        api_precision=api_precision(code),
        third_party_api_precision=third_party_api_precision(item, code),
        param_precision=param_precision(item, code),
        hallucination_density=hallucination_density(code),
        failure_type=failure_type,
        failure_message=failure_message,
    )


def aggregate(scores: List[SampleScore]) -> dict:
    # 把单题结果汇总成实验级指标，方便写报告和画表格。
    n = max(len(scores), 1)
    failure_buckets: Dict[str, int] = {}
    for s in scores:
        key = "pass" if s.tests_passed else s.failure_type
        failure_buckets[key] = failure_buckets.get(key, 0) + 1

    return {
        "N": len(scores),
        "SR": sum(s.syntax_ok for s in scores) / n,
        "TestPassRate": sum(s.tests_passed for s in scores) / n,
        "AP": sum(s.api_precision for s in scores) / n,
        "TPAP": sum(s.third_party_api_precision for s in scores) / n,
        "PP": sum(s.param_precision for s in scores) / n,
        "HD": sum(s.hallucination_density for s in scores) / n,
        "FailureBuckets": failure_buckets,
    }
