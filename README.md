## Installation and Setup Guide

This script requires your Google Gemini API key to be set as an environment variable.

### 1. Install the Library

If you haven't already, open your terminal and install the Google GenAI library for Python:

```bash
pip install -q -U google-generativeai
```
### 2. Set Your API Key

In the same terminal, set your API key as an environment variable.


On macOS or Linux:
```bash
export API_KEY="YOUR_GEMINI_API_KEY"
```

On Windows (Command Prompt):
```bash
set API_KEY="YOUR_GEMINI_API_KEY"
```

|Note: Replace "YOUR_GEMINI_API_KEY" with your actual key.

### 3. Run the Script

Once your environment is set up, run the application from your terminal:
```bash
python spam_classifier.py
```

### 4. Interact with the Script

The script will prompt you to paste your email. After pasting, press:

Ctrl+D (on Mac/Linux)

Ctrl+Z then Enter (on Windows)

# This will submit the text for analysis, and the result will be printed directly in your terminal.