# Agentic DevOps Suite 🚀

An intelligent toolbox of AI-powered agents designed to automate and optimize DevOps workflows. Built with **LangChain**, **LangGraph**, and **Google Gemini API**, this suite provides specialized agents for code quality, containerization, CI/CD automation, and infrastructure troubleshooting.

---

## 🌟 Key Features

### 1. 🔍 Code Review Agent
Performs deep analysis of Python/JS code or Git diffs.
- Detects logic bugs and security vulnerabilities.
- Suggests performance optimizations.
- Evaluates code quality and best practices.

### 2. 🐳 Dockerfile Generator Agent
Scans your project structure to generate optimized, production-ready Dockerfiles.
- Supports multi-stage builds.
- Implements security best practices (non-root users).
- Generates `.dockerignore` automatically.

### 3. 🛡️ CI/CD Pipeline Generator Agent
Analyzes your project to create YAML configurations for popular platforms.
- Supports **GitHub Actions** and **GitLab CI**.
- Includes stages for linting, testing, building, and deployment.

### 4. 🛠️ Infrastructure Troubleshooter Agent
Diagnoses system failures and bottlenecks using logs and a built-in RAG-based knowledge base.
- Analyzes 5xx errors, OOM, timeouts, and permission issues.
- Provides step-by-step resolution instructions with CLI commands.

---

## 🏗️ Technology Stack

- **Kernel**: Python 3.11+
- **Agent Orchestration**: LangChain & LangGraph
- **LLM**: Google Gemini 1.5 Flash / Pro
- **Environment**: Python-dotenv for secure configuration

---

## 🚀 Getting Started

### Prerequisites
- Python 3.11 or higher
- A Google AI (Gemini) API Key. Get one at [Google AI Studio](https://aistudio.google.com/).

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/agentic-devops-suite.git
   cd agentic-devops-suite
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment Variables:**
   Create a `.env` file in the root or within specific agent directories:
   ```env
   GOOGLE_API_KEY=your_api_key_here
   ```

---

## 📖 Usage Examples

### Code Review
```bash
python3 -m code_review_agent.main <path_to_file_or_dir>
```

### Generate Dockerfile
```bash
python3 -m dockerfile_agent.main <project_root_path>
```

### Generate CI/CD Pipeline
```bash
python3 -m cicd_agent.main <project_root_path> <github|gitlab>
```

### Troubleshoot Infrastructure
```bash
python3 -m troubleshoot_agent.main "error.log"
# OR provide a description
python3 -m troubleshoot_agent.main "Container is crashing with OOMKilled error"
```

---

## 📂 Project Structure

```text
├── cicd_agent/           # CI/CD Pipeline Generator
├── code_review_agent/    # Code Quality & Security Agent
├── dockerfile_agent/     # Optimized Dockerfile Generator
├── troubleshoot_agent/   # SRE & Diagnostic Agent
├── common_utils.py       # Shared utility functions
├── requirements.txt      # Core dependencies
└── .gitignore            # Git exclusion rules
```

---

## 🔒 Security & Best Practices
- **Prompt Safety**: Uses `ChatPromptTemplate` to prevent injection via user input.
- **Data Privacy**: No data is stored; all processing happens via the Gemini API.
- **Clean Code**: Modular design for easy extensibility.

## 🤝 Contributing
Contributions are welcome! Please open an issue or submit a pull request for any improvements.

## 📄 License
This project is licensed under the MIT License.

---
*Developed with ❤️ for the DevOps community.*
