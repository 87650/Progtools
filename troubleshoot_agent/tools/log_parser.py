import re

def parse_logs(log_content: str) -> str:
    """Extracts potential error messages and stack traces from logs."""
    # Simple regex to find ERROR, CRITICAL, FATAL
    error_patterns = [
        r'.*ERROR.*',
        r'.*CRITICAL.*',
        r'.*FATAL.*',
        r'.*Exception:.*',
        r'.*Traceback.*'
    ]
    
    findings = []
    lines = log_content.split('\n')
    for i, line in enumerate(lines):
        for pattern in error_patterns:
            if re.search(pattern, line, re.IGNORECASE):
                # Grab surrounding context
                start = max(0, i - 2)
                end = min(len(lines), i + 3)
                findings.append('\n'.join(lines[start:end]))
                break
                
    if not findings:
        return log_content[:2000] # Return first 2000 chars if no obvious errors
        
    return "\n---\n".join(findings[:20]) # Limit to 20 findings
