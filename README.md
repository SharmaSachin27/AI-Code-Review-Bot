# AI Code Review Bot

An AI-powered code review bot that automatically reviews GitLab merge requests using Google Gemini AI and posts review comments directly on your MRs.

## How It Works

1. A webhook triggers when a merge request is created/updated on GitLab
2. The bot fetches the code changes from GitLab
3. Google Gemini AI analyzes the code and generates review feedback
4. The bot posts the review comments back on the merge request

## Tech Stack

- **FastAPI** – Web framework for handling webhooks
- **Google Gemini AI** – AI model for code analysis
- **GitLab API** – Fetches MR diffs and posts comments
- **Python 3.10+**

## Setup

### 1. Clone the repository

```bash
git clone https://gitlab.com/RDXSachinsharma/ai-code-review-bot.git
cd ai-code-review-bot
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create `.env` file

Create a `.env` file in the project root with the following variables:

```env
GITLAB_TOKEN=your_gitlab_personal_access_token
GEMINI_API_KEY=your_google_gemini_api_key
GITLAB_PROJECT_ID=your_gitlab_project_id
```

| Variable | Description |
|----------|-------------|
| `GITLAB_TOKEN` | GitLab Personal Access Token (with `api` scope) |
| `GEMINI_API_KEY` | Google Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey) |
| `GITLAB_PROJECT_ID` | Numeric project ID (found on your GitLab project homepage) |

### 4. Run the server

```bash
uvicorn main:app --reload
```

### 5. Configure GitLab Webhook

1. Go to your GitLab project → **Settings** → **Webhooks**
2. Set URL to your server endpoint (e.g., `http://your-server/webhook`)
3. Select **Merge request events**
4. Save

## Project Structure

```
├── main.py                 # FastAPI app entry point
├── api/
│   └── github_webhook.py   # Webhook route handler
├── config/
│   └── settings.py         # Environment variable loader
├── services/
│   ├── gitlab_service.py   # GitLab API interactions
│   ├── gemini_service.py   # Gemini AI integration
│   └── review_service.py   # Review orchestration
├── prompts/
│   └── review_prompt.py    # AI prompt templates
├── .env                    # Environment variables (not committed)
└── requirements.txt        # Python dependencies
```

## License

MIT
