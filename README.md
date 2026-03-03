# Upwork Proposal Generator

A Streamlit app that takes your CV (PDF) and an Upwork job description, then generates:
- A tailored, platform-optimised proposal
- A skill gap analysis highlighting what the JD asks for that your CV doesn't cover

Supports both **Claude (Anthropic)** and **OpenAI (GPT-4o)** as AI backends, selectable via environment variable.

---

## Setup

### 1. Clone and install dependencies

```bash
git clone git@github.com:ArsalanYounus007/Upwork-proposal-generator.git
cd Upwork-proposal-generator
pip install -r requirements.txt
```

### 2. Configure environment variables

```bash
cp .env.example .env
```

Edit `.env` and fill in your API key(s):

```env
# Choose provider: anthropic | openai
PROVIDER=anthropic

ANTHROPIC_API_KEY=sk-ant-...
ANTHROPIC_MODEL=claude-sonnet-4-6

OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4o
```

### 3. Run the app

```bash
streamlit run app.py
```

The app opens at `http://localhost:8501`.

---

## Usage

1. **Upload CV** — Upload your CV as a PDF (text-based, not scanned image)
2. **Paste Job Description** — Copy the full job post from Upwork and paste it
3. **Click Generate** — The app runs two AI calls in sequence
4. **View results** — Switch between the **Proposal** and **Gap Analysis** tabs
5. **Download** — Use the download button to save the proposal as a `.txt` file

---

## Project Structure

```
├── app.py                    # Streamlit UI
├── src/
│   ├── cv_parser.py          # PDF text extraction (pdfplumber)
│   ├── ai_provider.py        # Multi-provider AI client (Claude / OpenAI)
│   ├── prompts.py            # Prompt templates
│   └── proposal_generator.py # Orchestration logic
├── .env.example
└── requirements.txt
```

---

## Switching AI providers

Set `PROVIDER` in your `.env` file:

| Value | Backend | Model env var |
|-------|---------|---------------|
| `anthropic` | Claude | `ANTHROPIC_MODEL` |
| `openai` | GPT-4o | `OPENAI_MODEL` |
