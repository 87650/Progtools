import subprocess

def execute_diagnostics(command: str) -> str:
    """Executes a diagnostic command safely (readonly)."""
    # Whitelist of safe diagnostic commands
    allowed = ['df -h', 'free -m', 'top -b -n 1', 'ps aux', 'docker ps', 'kubectl get pods']
    
    is_allowed = any(command.startswith(base) for base in allowed)
    if not is_allowed:
        return f"Error: Command '{command}' is not in the allowed diagnostic list."
        
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=10)
        return result.stdout if result.stdout else result.stderr
    except Exception as e:
        return f"Error executing command: {str(e)}"
