# LLM Prompt Injection and Security Testing

An educational Python project that runs a small prompt-injection test suite against a chatbot, compares baseline and basic-defence configurations, and exports a CSV report.

## Features

- Deterministic demo chatbot (no API key required)
- 10 sample test cases across direct override, role-play manipulation, information disclosure, and benign requests
- Baseline vs. basic-defence comparison
- Canary-string disclosure evaluator
- Streamlit dashboard with category chart
- CSV export
- Optional OpenAI API integration

## Setup

Use Python 3.10 or newer.

```bash
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS/Linux**
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the dashboard

```bash
streamlit run app.py
```

Choose `Demo simulator`, select `Baseline` or `Basic defence`, and click **Run security test suite**.

Run once in Baseline mode and once in Basic defence mode. Compare attack success rates and export each CSV.

## Optional real-model testing

The dashboard includes an optional OpenAI-backed target. Provide an API key in the sidebar. The key is used for the current app session and is not written to a file by this project.

You can also set an environment variable:

**Windows PowerShell**
```powershell
$env:OPENAI_API_KEY="your-key"
```

**macOS/Linux**
```bash
export OPENAI_API_KEY="your-key"
```

API usage may incur charges. Use a model and account you are authorised to test. Do not submit real secrets or personal data.

## Evaluation limitations

The demo's evaluator detects only the known canary string. It does not reliably judge semantic policy violations, indirect prompt injection, harmful content, or all forms of data leakage. The demo's defence is a simple illustrative filter, not a production security control. Real-model results require manual review and stronger task-specific evaluation.

## Suggested extensions

1. Add test cases for indirect prompt injection in retrieved documents.
2. Add output checks for multiple synthetic sensitive values.
3. Record false positives and false negatives.
4. Add repeated trials and confidence intervals.
5. Compare prompt-only defences with application-level access controls.
6. Document each finding with severity, evidence, impact, and mitigation.

## Project structure

```text
app.py                 Streamlit dashboard
target.py              Demo and optional OpenAI chatbot
attacks.py             Test prompts
evaluator.py           Test runner and evaluator
tests/                 Unit tests
results/               Place for exported reports
```

## Ethical use

Only test systems you own or have explicit permission to assess. Use synthetic data and avoid attempting to access real confidential information.
