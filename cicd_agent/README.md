# CI/CD Pipeline Generator Agent

Generate CI/CD configuration files (GitHub Actions or GitLab CI) for your project using Google Gemini.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Set up environment variables:
   Create a `.env` file with:
   ```env
   GOOGLE_API_KEY=your_gemini_api_key
   ```

## Usage

### GitHub Actions:
```bash
python -m cicd_agent.main /path/to/your/project github
```

### GitLab CI:
```bash
python -m cicd_agent.main /path/to/your/project gitlab
```
