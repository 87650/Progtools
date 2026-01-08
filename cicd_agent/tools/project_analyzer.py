import os

def analyze_project(root_path: str) -> str:
    """Analyzes requirements, test folders, and scripts to determine CI/CD steps."""
    analysis = []
    
    # Check for tests
    has_tests = False
    for root, dirs, files in os.walk(root_path):
        if 'test' in root.lower() or 'tests' in root.lower():
            has_tests = True
            break
    analysis.append(f"Has Tests: {has_tests}")
    
    # Check for dependencies
    deps = []
    if os.path.exists(os.path.join(root_path, 'package.json')):
        deps.append("Node.js (package.json)")
    if os.path.exists(os.path.join(root_path, 'requirements.txt')):
        deps.append("Python (requirements.txt)")
    if os.path.exists(os.path.join(root_path, 'go.mod')):
        deps.append("Go (go.mod)")
    
    analysis.append(f"Dependencies: {', '.join(deps)}")
    
    return "\n".join(analysis)

