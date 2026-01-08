import sys
import os
from .tools.log_parser import parse_logs
from .agent import TroubleshootAgent

def main():
    if len(sys.argv) < 2:
        print("Usage: python -m troubleshoot_agent.main <log_file_path_or_description>")
        return

    input_arg = sys.argv[1]
    
    if os.path.isfile(input_arg):
        try:
            with open(input_arg, 'r', encoding='utf-8') as f:
                content = f.read()
            print(f"Parsing log file: {input_arg}...")
            data = parse_logs(content)
        except Exception as e:
            print(f"Error reading file: {e}")
            return
    else:
        data = input_arg

    agent = TroubleshootAgent()
    print("Analyzing the issue...")
    result = agent.run(data)

    if result.get("error"):
        print(f"\033[91mError: {result['error']}\033[0m")
    else:
        diagnosis = result.get("diagnosis", "No diagnosis generated.")
        print("\n\033[94m" + "╔" + "═"*70 + "╗")
        print("║" + " "*26 + "DIAGNOSIS REPORT" + " "*28 + "║")
        print("╠" + "═"*70 + "╣\033[0m")
        print(diagnosis)
        print("\033[94m╚" + "═"*70 + "╝\033[0m")

if __name__ == "__main__":
    main()

