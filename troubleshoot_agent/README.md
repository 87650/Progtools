# Infrastructure Troubleshooter Agent

Diagnose infrastructure problems and log errors using Google Gemini and a ReAct-style agent.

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

### Analyze a log file:
```bash
python -m troubleshoot_agent.main /path/to/error.log
```

### Analyze a description:
```bash
python -m troubleshoot_agent.main "The application is returning 502 error and pods are in CrashLoopBackOff"
```
