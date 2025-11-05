from core.utils import detect_language
from core.types import Language
from analyzers.python_anlyzer import PythonAnalyzer
from analyzers.languare_analyzers import (
    JavaScriptAnalyzer, GoAnalyzer, CSharpAnalyzer,
    RustAnalyzer, PHPAnalyzer, CppAnalyzer, JavaAnalyzer, CAnalyzer,
    KotlinAnalyzer, RubyAnalyzer, OCamlAnalyzer, BashAnalyzer,
    VBAnalyzer, PerlAnalyzer, PascalAnalyzer, CobolAnalyzer,
    RAnalyzer, FortranAnalyzer, HaskellAnalyzer, AssemblyAnalyzer,
    ObjectiveCAnalyzer, SwiftAnalyzer, PrologAnalyzer, RegexAnalyzer
)
import os, threading
from datetime import datetime


def analyze_file_threaded(file_path: str) -> dict:
    """Analyze a single file in a thread-safe way."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            code = f.read()

        lang = detect_language(file_path)

        analyzer_map = {
            Language.PYTHON: PythonAnalyzer,
            Language.JAVASCRIPT: JavaScriptAnalyzer,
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
            Language.PROLOG: PrologAnalyzer,
        }

        analyzer_class = analyzer_map.get(lang, RegexAnalyzer)
        analyzer = analyzer_class(code, file_path)
        result = analyzer.analyze()

        return {
            "id": os.urandom(8).hex(),
            "filename": os.path.basename(file_path),
            "language": lang.value,
            "created_at": datetime.utcnow().isoformat(),
            **result
        }

    except Exception as e:
        return {"file": file_path, "status": "error", "error": str(e)}


def analyze_multiple_files(file_list: list[str], max_threads: int = 4):
    """Run analysis on multiple files using threads."""
    results = []
    threads = []

    def worker(file_path):
        res = analyze_file_threaded(file_path)
        results.append(res)

    for file_path in file_list:
        thread = threading.Thread(target=worker, args=(file_path,))
        thread.start()
        threads.append(thread)

        if len(threads) >= max_threads:
            for t in threads:
                t.join()
            threads = []

    for t in threads:
        t.join()

    return results

def collect_files_from_paths(paths: list[str]) -> list[str]:
    """Collect all supported source files from given file or directory paths."""
    supported_exts = {".py", ".java", ".cpp", ".c", ".js", ".ts"}
    collected_files = []

    for path in paths:
        if os.path.isfile(path):
            collected_files.append(path)
        elif os.path.isdir(path):
            for root, _, files in os.walk(path):
                for f in files:
                    if os.path.splitext(f)[1].lower() in supported_exts:
                        collected_files.append(os.path.join(root, f))
    return collected_files