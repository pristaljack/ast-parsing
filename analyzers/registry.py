from datetime import datetime
import hashlib
from dataclasses import dataclass, field, asdict
from core.types import Language, AnalysisResult
from security.secrets import find_secrets
from core.utils import detect_language
from python_anlyzer import PythonAnalyzer
from languare_analyzers import JavaAnalyzer, JavaScriptAnalyzer, GoAnalyzer, CSharpAnalyzer, RustAnalyzer, PHPAnalyzer, CppAnalyzer, CAnalyzer,KotlinAnalyzer,RubyAnalyzer, PrologAnalyzer
from languare_analyzers import OCamlAnalyzer,BashAnalyzer, VBAnalyzer, PerlAnalyzer, CobolAnalyzer, PascalAnalyzer, RAnalyzer, FortranAnalyzer, HaskellAnalyzer, AssemblyAnalyzer, ObjectiveCAnalyzer, SwiftAnalyzer
ANALYZER_MAP = {
    Language.PYTHON: PythonAnalyzer,
    Language.JAVASCRIPT: JavaScriptAnalyzer,
    Language.TYPESCRIPT: JavaScriptAnalyzer,
    Language.GO: GoAnalyzer,
    Language.CSHARP: CSharpAnalyzer,
    Language.RUST: RustAnalyzer,
    Language.PHP: PHPAnalyzer,
    Language.CPP: CppAnalyzer,
    Language.JAVA: JavaAnalyzer,
    Language.C: CAnalyzer,
    Language.KOTLIN: KotlinAnalyzer,
    Language.RUBY: RubyAnalyzer,
    Language.OCAML: OCamlAnalyzer,
    Language.BASH: BashAnalyzer,
    Language.VB: VBAnalyzer,
    Language.PERL: PerlAnalyzer,
    Language.PASCAL: PascalAnalyzer,
    Language.COBOL: CobolAnalyzer,
    Language.R: RAnalyzer,
    Language.FORTRAN: FortranAnalyzer,
    Language.HASKELL: HaskellAnalyzer,
    Language.ASSEMBLY: AssemblyAnalyzer,
    Language.OBJECTIVEC: ObjectiveCAnalyzer,
    Language.SWIFT: SwiftAnalyzer,
    Language.PROLOG: PrologAnalyzer

}

# Main Analysis Function

def analyze_file(code: str, filename: str) -> AnalysisResult:
    language = detect_language(filename)
    if not language:
        raise ValueError(f"Unsupported file type: {filename}")
    
    analyzer_class = ANALYZER_MAP.get(language)
    if not analyzer_class:
        raise ValueError(f"No analyzer for language: {language}")
    
    try:
        analyzer = analyzer_class(code, filename)
        facts = analyzer.analyze()
    except Exception as e:
        facts = {
            "error": str(e),
            "functions": [],
            "loops": [],
            "conditionals": [],
            "variables": [],
            "classes": [],
            "imports": [],
            "calls": [],
            "num_loops": 0,
            "loop_types": [],
            "num_variables": 0,
            "num_functions": 0,
            "num_classes": 0,
            "cyclomatic_complexity": 1,
        }
    
    # Rules checking (Python only for now)
    rules_findings = []
    if language == Language.PYTHON and hasattr(analyzer, 'check_rules'):
        try:
            rules_findings = analyzer.check_rules()
        except:
            pass
    
    # Taint analysis (Python only for now)
    taint_findings = []
    if language == Language.PYTHON and hasattr(analyzer, 'taint_analysis'):
        try:
            taint_findings = analyzer.taint_analysis()
        except:
            pass
    
    # Secrets detection (all languages)
    secrets = find_secrets(code, filename)
    
    # Generate unique ID
    analysis_id = hashlib.sha256(
        f"{filename}{datetime.now().isoformat()}".encode()
    ).hexdigest()[:16]
    
    # Serialize findings
    def serialize_finding(f):
        return {
            "rule_id": f.rule_id,
            "message": f.message,
            "severity": f.severity.value,
            "span": asdict(f.span),
            "filename": f.filename,
            "function": f.function,
        }
    
    # Create result
    result = AnalysisResult(
        id=analysis_id,
        filename=filename,
        language=language.value,
        source=code[:500],  # First 500 chars
        created_at=datetime.now().isoformat(),
        facts=facts,
        length=len(code.split('\n')),
        secrets=[serialize_finding(f) for f in secrets],
        taints=[serialize_finding(f) for f in taint_findings],
        rules=[serialize_finding(f) for f in rules_findings],
        title=f"Analysis of {filename}",
        message=f"Analyzed {language.value} file: {len(secrets) + len(taint_findings) + len(rules_findings)} findings",
        num_loops=facts.get("num_loops", 0),
        loop_types=facts.get("loop_types", []),
        num_variables=facts.get("num_variables", 0),
        num_functions=facts.get("num_functions", 0),
        cyclomatic_complexity=facts.get("cyclomatic_complexity", 1),
    )
    
    return result

