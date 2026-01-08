import sys
import os
from .tools.project_scanner import scan_project
from .agent import DockerfileAgent

def main():
    if len(sys.argv) < 2:
        print("Usage: python -m dockerfile_agent.main <project_root_path>")
        return

    path = sys.argv[1]
    if not os.path.isdir(path):
        print(f"Error: {path} is not a directory.")
        return

    print(f"Scanning project: {path}...")
    info = scan_project(path)
    
    agent = DockerfileAgent()
    print("Generating Dockerfile and .dockerignore...")
    result = agent.run(info)

    if result.get("error"):
        print(f"Error: {result['error']}")
    else:
        dockerfile = result.get("dockerfile", "")
        dockerignore = result.get("dockerignore", "")
        with open("Dockerfile", "w") as f:
            f.write(str(dockerfile))
        with open(".dockerignore", "w") as f:
            f.write(str(dockerignore))
        print("Successfully generated Dockerfile and .dockerignore")

if __name__ == "__main__":
    main()
