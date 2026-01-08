import os

def scan_project(root_path: str) -> str:
    """Scans the project to identify language and dependencies."""
    structure = []
    relevant_files = {}
    
    for root, dirs, files in os.walk(root_path):
        # Skip common non-source dirs
        if any(skip in root for skip in ['node_modules', '.git', '__pycache__', 'venv', '.venv']):
            continue
            
        rel_path = os.path.relpath(root, root_path)
        if rel_path == '.':
            rel_path = ''
        
        for file in files:
            file_path = os.path.join(rel_path, file)
            structure.append(file_path)
            
            # Read content of small config files
            if file in ['package.json', 'requirements.txt', 'Pipfile', 'go.mod', 'pom.xml', 'build.gradle']:
                try:
                    full_path = os.path.join(root_path, file_path)
                    with open(full_path, 'r', encoding='utf-8') as f:
                        relevant_files[file] = f.read()
                except:
                    pass

    output = "Project Structure:\n" + "\n".join(structure[:100]) # Limit to 100 files
    output += "\n\nRelevant Configuration Files:\n"
    for filename, content in relevant_files.items():
        output += f"--- {filename} ---\n{content}\n"
        
    return output
