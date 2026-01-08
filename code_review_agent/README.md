# Code Review Agent

Automatically review code for bugs, vulnerabilities, and improvements using Google Gemini.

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

### Review a single file:
```bash
python -m code_review_agent.main path/to/file.py
```

### Review git changes:
```bash
python -m code_review_agent.main path/to/repo --diff
```
