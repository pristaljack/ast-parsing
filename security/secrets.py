
SECRET_PATTERNS = [
    (re.compile(r"AKIA[0-9A-Z]{16}"), "AWS Access Key"),
    (re.compile(r"(?i)aws_secret_access_key\s*[:=]\s*['\"]([A-Za-z0-9/+=]{40})['\"]"), "AWS Secret"),
    (re.compile(r"-----BEGIN (?:RSA|EC|DSA|OPENSSH) PRIVATE KEY-----"), "Private Key"),
    (re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,48}"), "Slack Token"),
    (re.compile(r"ghp_[A-Za-z0-9]{36}"), "GitHub Token"),
    (re.compile(r"sk-[A-Za-z0-9]{48}"), "OpenAI API Key"),
    (re.compile(r"(?i)api[_-]?key\s*[:=]\s*['\"]([A-Za-z0-9]{32,})['\"]"), "Generic API Key"),
    (re.compile(r"(?i)password\s*[:=]\s*['\"]([^'\"]{8,})['\"]"), "Hardcoded Password"),
    (re.compile(r"(?i)secret\s*[:=]\s*['\"]([^'\"]{16,})['\"]"), "Generic Secret"),
]

def find_secrets(code: str, filename: str) -> list[Finding]:
    findings = []
    for pattern, label in SECRET_PATTERNS:
        for match in pattern.finditer(code):
            line = code[:match.start()].count('\n') + 1
            findings.append(Finding(
                "SECRET-001",
                f"Potential secret detected: {label}",
                Severity.ERROR,
                Span(line, 0),
                filename
            ))
    
# Entropy check for high-entropy strings
    for match in re.finditer(r"['\"]([A-Za-z0-9+/=]{32,})['\"]", code):
        token = match.group(1)
        if _shannon_entropy(token) >= 4.0:
            line = code[:match.start()].count('\n') + 1
            findings.append(Finding(
                "SECRET-ENTROPY",
                "High-entropy string detected (possible secret)",
                Severity.WARNING,
                Span(line, 0),
                filename
            ))
    
    return findings

def _shannon_entropy(s: str) -> float:
    if not s:
        return 0.0
    freq = {c: s.count(c) for c in set(s)}
    length = len(s)
    return -sum((count/length) * math.log2(count/length) for count in freq.values())

