# Dockerfile Generator Agent

Analyze your project and generate a production-ready, multi-stage Dockerfile and .dockerignore using Google Gemini.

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

```bash
python -m dockerfile_agent.main /path/to/your/project
```
