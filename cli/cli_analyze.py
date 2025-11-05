from analyzers.registry import analyze_file
import sys, os, json
from dataclasses import dataclass, field, asdict

def cli_analyze(filepath: str):
    """Analyze a file from command line"""
    if not os.path.exists(filepath):
        print(f"Error: File not found: {filepath}", file=sys.stderr)
        sys.exit(1)
    
    with open(filepath, "r", encoding="utf-8", errors="replace") as f:
        code = f.read()
    
    try:
        result = analyze_file(code, os.path.basename(filepath))
        print(json.dumps(asdict(result), indent=2))
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
