from __future__ import annotations

import ast
import hashlib
import json
import os
import re
import sys
import math
from dataclasses import dataclass, field, asdict
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Optional, Any
import threading

# from fastapi import FastAPI, UploadFile, Form, File, HTTPException
# from fastapi.responses import HTMLResponse, JSONResponse
# from fastapi.middleware.cors import CORSMiddleware
# import httpx
from jinja2 import Environment, DictLoader, select_autoescape
from pydantic import BaseModel
class RegexAnalyzer:
    """Base analyzer using regex patterns for languages without AST parser"""
    
    LOOP_PATTERNS = []
    FUNCTION_PATTERNS = []
    VARIABLE_PATTERNS = []
    CONDITIONAL_PATTERNS = []
    CLASS_PATTERNS = []
    IMPORT_PATTERNS = []
    
    def __init__(self, code: str, filename: str):
        self.code = code
        self.filename = filename
        self.lines = code.split('\n')
    
    def analyze(self) -> dict:
        loops = self._find_loops()
        functions = self._find_functions()
        variables = self._find_variables()
        conditionals = self._find_conditionals()
        classes = self._find_classes()
        imports = self._find_imports()
        
        loop_types = list(set(l["type"] for l in loops))
        
        return {
            "functions": functions,
            "loops": loops,
            "conditionals": conditionals,
            "variables": variables,
            "classes": classes,
            "imports": imports,
            "calls": [],
            "num_loops": len(loops),
            "loop_types": loop_types,
            "num_variables": len(variables),
            "num_functions": len(functions),
            "num_classes": len(classes),
            "cyclomatic_complexity": self._calc_complexity(),
        }
    
    def _find_loops(self):
        loops = []
        for i, line in enumerate(self.lines, 1):
            for pattern, loop_type in self.LOOP_PATTERNS:
                if re.search(pattern, line):
                    loops.append({"type": loop_type, "line": i})
        return loops
    
    def _find_functions(self):
        functions = []
        seen = set()
        for i, line in enumerate(self.lines, 1):
            for pattern in self.FUNCTION_PATTERNS:
                match = re.search(pattern, line)
                if match:
                    name = match.group(1) if match.groups() else "anonymous"
                    if name not in seen:
                        seen.add(name)
                        functions.append({"name": name, "line": i, "complexity": 1})
        return functions
    
    def _find_variables(self):
        variables = []
        seen = set()
        for i, line in enumerate(self.lines, 1):
            for pattern in self.VARIABLE_PATTERNS:
                matches = re.finditer(pattern, line)
                for match in matches:
                    if match.groups():
                        name = match.group(1)
                        if name and name not in seen:
                            seen.add(name)
                            variables.append({"name": name, "line": i, "type": "declaration"})
        return variables
    
    def _find_conditionals(self):
        conditionals = []
        for i, line in enumerate(self.lines, 1):
            for pattern in self.CONDITIONAL_PATTERNS:
                if re.search(pattern, line):
                    conditionals.append({"type": "conditional", "line": i})
                    break
        return conditionals
    
    def _find_classes(self):
        classes = []
        seen = set()
        for i, line in enumerate(self.lines, 1):
            for pattern in self.CLASS_PATTERNS:
                match = re.search(pattern, line)
                if match and match.group(1) not in seen:
                    seen.add(match.group(1))
                    classes.append({"name": match.group(1), "line": i, "methods": []})
        return classes
    
    def _find_imports(self):
        imports = []
        for i, line in enumerate(self.lines, 1):
            for pattern in self.IMPORT_PATTERNS:
                match = re.search(pattern, line)
                if match:
                    imports.append({"module": match.group(1), "line": i})
        return imports
    
    def _calc_complexity(self):
        complexity = 1
        keywords = ['if', 'else', 'for', 'while', 'case', 'catch', '&&', '||', 'switch']
        for line in self.lines:
            for kw in keywords:
                complexity += line.count(kw)
        return min(complexity, 100)  # Cap at 100