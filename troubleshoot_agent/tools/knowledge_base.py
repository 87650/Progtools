def get_kb_info(error_keyword: str) -> str:
    """Mock knowledge base for infrastructure issues."""
    kb = {
        "502 Bad Gateway": "Often caused by the backend service being down or the proxy (Nginx/HAProxy) being unable to reach it. Check service status and network connectivity.",
        "OOMKilled": "Out Of Memory. The container was killed because it exceeded its memory limit. Increase resource limits or optimize application memory usage.",
        "CrashLoopBackOff": "The pod is crashing repeatedly after starting. Check logs, readiness/liveness probes, and entrypoint scripts.",
        "Connection refused": "The service is not listening on the specified port, or a firewall is blocking the connection. Verify port binding and network policies.",
        "Internal Server Error": "The server encountered an unexpected condition. Check application-level logs for stack traces.",
        "504 Gateway Timeout": "The server, acting as a gateway, did not receive a timely response from the upstream server. Check backend performance and timeout settings.",
        "DiskFull": "The system is out of disk space. Check /var/lib/docker or database storage volumes.",
        "Permission denied": "The application lacks necessary file or network permissions. Check user UID/GID and filesystem ACLs."
    }
    
    for key, value in kb.items():
        if error_keyword.lower() in key.lower():
            return f"{key}: {value}"
    
    return "No specific KB entry found for this keyword."
