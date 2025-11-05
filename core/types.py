from dataclasses import dataclass, field
from enum import Enum
from typing import Optional
class Language(str, Enum):
    PYTHON = "python"
    JAVASCRIPT = "javascript"
    TYPESCRIPT = "typescript"
    GO = "go" 
    CSHARP = "csharp"
    RUST = "rust"
    PHP = "php"
    CPP = "cpp"
    JAVA = "java"
    C = "c"
    KOTLIN = "kotlin"
    RUBY = "ruby"
    OCAML = "ocaml"
    BASH = "bash"
    VB = "vb"
    PERL = "perl"
    PASCAL = "pascal"
    COBOL = "cobol"
    R = "r"
    FORTRAN = "fortran"
    HASKELL = "haskell"
    ASSEMBLY = "assembly"
    OBJECTIVEC = "objectivec"
    SWIFT = "swift"
    PROLOG = "prolog"

class Severity(str, Enum):
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"

@dataclass(slots=True)
class Span:
    line: int
    col: int
    end_line: Optional[int] = None
    end_col: Optional[int] = None

@dataclass(slots=True)
class Finding:
    rule_id: str
    message: str
    severity: Severity
    span: Span
    filename: str
    function: Optional[str] = None
    extra: dict = field(default_factory=dict)

@dataclass
class AnalysisResult:
    id: str
    filename: str
    language: str
    source: str
    created_at: str
    facts: dict
    length: int
    secrets: list[dict]
    taints: list[dict]
    rules: list[dict]
    title: str
    message: str
    num_loops: int
    loop_types: list[str]
    num_variables: int
    num_functions: int
    cyclomatic_complexity: int
    sbom: Optional[dict] = None
    vulns: Optional[list[dict]] = None
