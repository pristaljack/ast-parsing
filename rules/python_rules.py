import ast 
from core.types import Finding, Severity, Span

class PythonRule:
    def check(self, tree, filename) -> list[Finding]:
        return []

class MutableDefaultRule(PythonRule):
    def check(self, tree, filename):
        findings = []
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                for default in node.args.defaults:
                    if isinstance(default, (ast.List, ast.Dict, ast.Set)):
                        findings.append(Finding(
                            "PY001",
                            f"Mutable default argument in function '{node.name}'",
                            Severity.WARNING,
                            Span(node.lineno, node.col_offset),
                            filename,
                            node.name
                        ))
        return findings

class BareExceptRule(PythonRule):
    def check(self, tree, filename):
        findings = []
        for node in ast.walk(tree):
            if isinstance(node, ast.ExceptHandler) and node.type is None:
                findings.append(Finding(
                    "PY002",
                    "Bare except clause detected",
                    Severity.WARNING,
                    Span(node.lineno, node.col_offset),
                    filename
                ))
        return findings

PYTHON_RULES = [MutableDefaultRule(), BareExceptRule()]
