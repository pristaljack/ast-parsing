A Static Application Security Testing (SAST) platform built with FastAPI and Python, capable of analyzing multiple programming languages, secrets, loops, functions, etc.
It supports parallel scanning, AST-based Python analysis, and regex-based analysis for other languages.

Features:

Multi-language Support: Python, Java, C++, JavaScript, TypeScript, Go, C#, PHP, Rust, and more.

AST-based Python Analysis for precise static checks.

Regex-based analyzers for other languages.

Secret detection (API keys, tokens, passwords, private keys).

Taint analysis for insecure data flows in Python.

Cyclomatic complexity and function/variable detection.

Threaded scanning for performance on large codebases.

FastAPI web interface and CLI support.

folder structure:

AST_PARSER/
│
├── cli/
├── main.py
├── analyzers/
├── concurrency/
├── core/
├── security/
├── rules/
├── readme.txt
└── requirements.txt
