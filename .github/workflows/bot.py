import os
from github import Github, Auth
from groq import Groq

# 1. Grab credentials securely from GitHub Actions environment
github_token = os.environ.get("GITHUB_TOKEN")
groq_key = os.environ.get("GROQ_API_KEY")
repo_name = os.environ.get("REPO_NAME")
pr_number = int(os.environ.get("PR_NUMBER"))

print(f"Starting review for PR #{pr_number} in {repo_name}...")

# 2. Connect to GitHub and get the Pull Request
auth = Auth.Token(github_token)
g = Github(auth=auth)
repo = g.get_repo(repo_name)
pr = repo.get_pull(pr_number)

# 3. Get the raw diff (the code that changed)
diff_url = pr.diff_url
# PyGithub doesn't fetch raw diffs easily, so we use the requests library internally via the token
headers = {"Authorization": f"Bearer {github_token}", "Accept": "application/vnd.github.v3.diff"}
import requests
response = requests.get(pr.url, headers=headers)
pr_diff = response.text

print("Sending PR changes to Qwen (Groq) for analysis...")

# 4. Have the AI review the changes
client = Groq(api_key=groq_key)
chat_completion = client.chat.completions.create(
    model="qwen/qwen3.6-27b",
    messages=[
        {
            "role": "system",
            "content": "You are an expert Senior Developer reviewing a Pull Request. Read the following git diff. Point out any bugs, security flaws, or performance issues. If the code looks good, summarize what the PR does. Keep your response concise and formatted in Markdown."
        },
        {
            "role": "user",
            "content": f"Here is the PR diff:\n\n{pr_diff[:6000]}" # Limit size for safety
        }
    ],
    extra_body={"reasoning_effort": "default"}
)

ai_review = chat_completion.choices[0].message.content

print("Posting comment to GitHub...")

# 5. Post the AI's review as a comment on the Pull Request
pr.create_issue_comment(f"### 🤖 AI Code Review\n\n{ai_review}")
print("Done!")