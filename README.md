# AI Code Review Bot 🤖

An automated CI/CD pipeline that leverages the Groq API and Large Language Models to provide real-time, intelligent code reviews directly on GitHub Pull Requests.

## 🚀 Features
* **Automated Triggering:** Runs automatically via GitHub Actions whenever a Pull Request is opened or updated.
* **Intelligent Analysis:** Uses the ultra-fast Qwen model (powered by Groq) to analyze Git diffs.
* **Actionable Feedback:** Posts formatted code reviews, highlighting potential bugs, sloppy code, and best practices right in the PR comments.
* **Secure Pipeline:** Manages sensitive API keys and tokens completely securely using GitHub Secrets.

## 🛠️ Tech Stack
* **Language:** Python
* **CI/CD:** GitHub Actions
* **AI Provider:** Groq API
* **Version Control:** Git / GitHub

## ⚙️ How It Works
1. A developer creates or updates a Pull Request.
2. GitHub Actions detects the event and provisions a secure cloud runner.
3. The Python script (`bot.py`) is triggered and extracts the code diffs.
4. The code is sent to the Groq API for structural and logical analysis.
5. The bot formats the AI's feedback and posts it as a comment on the Pull Request in under 20 seconds.

## 📸 See It In Action
*(Drag and drop the screenshot of your PR comment here!)*