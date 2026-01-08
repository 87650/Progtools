import sys
import os
from .tools.project_analyzer import analyze_project
from .agent import CICDAgent

def main():
    if len(sys.argv) < 3:
        print("Usage: python -m cicd_agent.main <project_root_path> <platform (github|gitlab)>")
        return

    path = sys.argv[1]
    platform = sys.argv[2].lower()
    
    if platform not in ['github', 'gitlab']:
        print("Error: Platform must be 'github' or 'gitlab'")
        return

    if not os.path.isdir(path):
        print(f"Error: {path} is not a directory.")
        return

    print(f"Analyzing project: {path} for {platform}...")
    info = analyze_project(path)
    
    agent = CICDAgent()
    result = agent.run(info, platform)

    if result.get("error"):
        print(f"Error: {result['error']}")
    else:
        yaml_content = result.get("pipeline_yaml", "")
        filename = "main.yml" if platform == "github" else ".gitlab-ci.yml"
        if platform == "github":
            os.makedirs(".github/workflows", exist_ok=True)
            filename = ".github/workflows/main.yml"
            
        with open(filename, "w") as f:
            f.write(str(yaml_content))
        print(f"Successfully generated CI/CD pipeline: {filename}")

if __name__ == "__main__":
    main()

