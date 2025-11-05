from core.types import Finding, Severity, Span
from rules.python_rules import PYTHON_RULES
import ast
class PythonAnalyzer:
    def __init__(self, code: str, filename: str):
        self.code = code
        self.filename = filename
        self.tree = None
        try:
            self.tree = ast.parse(code)
        except SyntaxError as e:
            raise ValueError(f"Python SyntaxError: {e}")

    def analyze(self) -> dict:
        if not self.tree:
            return {}
        
        visitor = PythonFactsVisitor()
        visitor.visit(self.tree)
        
        loops = visitor.facts["loops"]
        loop_types = list(set(l["type"] for l in loops))
        
        return {
            "functions": visitor.facts["functions"],
            "loops": loops,
            "conditionals": visitor.facts["conditionals"],
            "variables": visitor.facts["variables"],
            "imports": visitor.facts["imports"],
            "classes": visitor.facts["classes"],
            "calls": visitor.facts["calls"],
            "num_loops": len(loops),
            "loop_types": loop_types,
            "num_variables": len(visitor.facts["variables"]),
            "num_functions": len(visitor.facts["functions"]),
            "num_classes": len(visitor.facts["classes"]),
            "cyclomatic_complexity": visitor.total_complexity,
        }

    def check_rules(self) -> list[Finding]:
        findings = []
        for rule in PYTHON_RULES:
            findings.extend(rule.check(self.tree, self.filename))
        return findings

    def taint_analysis(self) -> list[Finding]:
        tv = PythonTaintVisitor()
        tv.filename = self.filename
        tv.visit(self.tree)
        return tv.findings

class PythonFactsVisitor(ast.NodeVisitor):
    def __init__(self):
        self.facts = {
            "functions": [],
            "loops": [],
            "conditionals": [],
            "variables": [],
            "imports": [],
            "classes": [],
            "calls": [],
        }
        self.total_complexity = 0
        self.variables_seen = set()

    def visit_FunctionDef(self, node):
        complexity = self._calc_complexity(node)
        self.total_complexity += complexity
        self.facts["functions"].append({
            "name": node.name,
            "line": node.lineno,
            "args": [a.arg for a in node.args.args],
            "complexity": complexity,
        })
        self.generic_visit(node)

    visit_AsyncFunctionDef = visit_FunctionDef

    def visit_ClassDef(self, node):
        self.facts["classes"].append({
            "name": node.name,
            "line": node.lineno,
            "methods": [n.name for n in node.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))],
        })
        self.generic_visit(node)

    def visit_For(self, node):
        self.facts["loops"].append({"type": "for", "line": node.lineno})
        self.generic_visit(node)

    def visit_While(self, node):
        self.facts["loops"].append({"type": "while", "line": node.lineno})
        self.generic_visit(node)

    def visit_If(self, node):
        self.facts["conditionals"].append({"type": "if", "line": node.lineno})
        self.generic_visit(node)

    def visit_Assign(self, node):
        for target in node.targets:
            if isinstance(target, ast.Name) and target.id not in self.variables_seen:
                self.variables_seen.add(target.id)
                self.facts["variables"].append({
                    "name": target.id,
                    "line": node.lineno,
                    "type": "assignment"
                })
        self.generic_visit(node)

    def visit_Import(self, node):
        for alias in node.names:
            self.facts["imports"].append({
                "module": alias.name,
                "alias": alias.asname,
                "line": node.lineno
            })
        self.generic_visit(node)

    def visit_ImportFrom(self, node):
        for alias in node.names:
            self.facts["imports"].append({
                "module": f"{node.module}.{alias.name}" if node.module else alias.name,
                "alias": alias.asname,
                "line": node.lineno
            })
        self.generic_visit(node)

    def visit_Call(self, node):
        func_name = self._get_name(node.func)
        self.facts["calls"].append({
            "function": func_name,
            "line": node.lineno
        })
        self.generic_visit(node)

    def _get_name(self, node):
        if isinstance(node, ast.Name):
            return node.id
        elif isinstance(node, ast.Attribute):
            return f"{self._get_name(node.value)}.{node.attr}"
        return "<unknown>"

    def _calc_complexity(self, node):
        complexity = 1
        for n in ast.walk(node):
            if isinstance(n, (ast.If, ast.For, ast.While, ast.And, ast.Or, 
                            ast.ExceptHandler, ast.With, ast.BoolOp)):
                complexity += 1
        return complexity

class PythonTaintVisitor(ast.NodeVisitor):
    TAINT_SOURCES = {"input", "request.args.get", "request.form"}
    SINKS = {"eval", "exec", "os.system", "subprocess.run"}

    def __init__(self):
        self.tainted = set()
        self.findings = []
        self.filename = "<memory>"

    def visit_Assign(self, node):
        if self._is_tainted(node.value):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    self.tainted.add(target.id)
        self.generic_visit(node)

    def visit_Call(self, node):
        func_name = self._get_name(node.func)
        if func_name in self.SINKS:
            for arg in node.args:
                if self._is_tainted(arg):
                    self.findings.append(Finding(
                        "TAINT-001",
                        f"Tainted data flows into sink '{func_name}'",
                        Severity.ERROR,
                        Span(node.lineno, node.col_offset),
                        self.filename
                    ))
        self.generic_visit(node)

    def _is_tainted(self, node):
        if isinstance(node, ast.Call):
            return self._get_name(node.func) in self.TAINT_SOURCES
        elif isinstance(node, ast.Name):
            return node.id in self.tainted
        return False

    def _get_name(self, node):
        if isinstance(node, ast.Name):
            return node.id
        elif isinstance(node, ast.Attribute):
            return f"{self._get_name(node.value)}.{node.attr}"
        return ""
