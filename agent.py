from github import Github, Auth
import tree_sitter_python
from tree_sitter import Language, Parser
from groq import Groq
import os

# --- 1. SETUP YOUR KEYS ---
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN", "YOUR_GITHUB_TOKEN")
GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "YOUR_GROQ_API_KEY")

print("1. Ingesting Code from GitHub...")
# --- 2. THE INGESTION LAYER ---
auth = Auth.Token(GITHUB_TOKEN)
g = Github(auth=auth)
repo = g.get_repo("psf/requests")

# Fetching a real, complex file
file_data = repo.get_contents("src/requests/sessions.py")
raw_code = file_data.decoded_content.decode('utf-8')

print("2. Parsing AST Skeleton...")
# --- 3. THE PARSER LAYER ---
PY_LANGUAGE = Language(tree_sitter_python.language())
parser = Parser(PY_LANGUAGE)
tree = parser.parse(raw_code.encode('utf-8'))

skeleton_parts = []
def extract_skeleton(node):
    if node.type in ['class_definition', 'function_definition']:
        for child in node.children:
            if child.type == 'identifier':
                name = child.text.decode('utf8')
                skeleton_parts.append(f"Found {node.type}: {name}")
                break
    
    for child in node.children:
        extract_skeleton(child)

extract_skeleton(tree.root_node)
skeleton_string = "\n".join(skeleton_parts)

# --- 4. THE DUAL-BRAIN AI LAYER ---
client = Groq(api_key=GROQ_API_KEY)

print("3. Fast Brain (Llama 3.1): Generating Architecture Docs...")
# Brain 1: Fast Summarization
summary_response = client.chat.completions.create(
    model="llama-3.1-8b-instant", 
    messages=[
        {
            "role": "system",
            "content": "You are an expert AI codebase analyzer. Write a short, 2-3 sentence summary explaining what this specific file is responsible for based on its structural skeleton."
        },
        {
            "role": "user",
            "content": skeleton_string
        }
    ]
)
architecture_summary = summary_response.choices[0].message.content

print("4. Deep Brain (Qwen 3.6): Analyzing for Refactors...")
# Brain 2: Deep Refactoring
# We send the first 3000 characters of the raw code to keep the response fast and focused
refactor_response = client.chat.completions.create(
    model="qwen/qwen3.6-27b",
    messages=[
        {
            "role": "system", 
            "content": "You are a Senior Python Code Reviewer. Review the provided code snippet. Identify ONE specific area that could be refactored for better performance, modern Python syntax, or readability. Provide the improved code snippet and a brief explanation."
        },
        {
            "role": "user", 
            "content": raw_code[:3000] 
        }
    ],
    extra_body={"reasoning_effort": "default"}
)
refactor_suggestion = refactor_response.choices[0].message.content

# --- 5. THE REPORT GENERATOR LAYER ---
print("\n5. Generating Final Developer Report...")

report_content = f"""# Autonomous Codebase Report

## Analyzed File: `sessions.py` (from `psf/requests`)

### 🏗️ Architecture Summary (Fast Analysis)
{architecture_summary}

---

### 🛠️ Senior Engineer Code Review (Deep Analysis)
{refactor_suggestion}

---
*Generated autonomously by your AI Agent using Llama 3.1 & Qwen 3.6*
"""

with open("final_developer_report.md", "w", encoding="utf-8") as file:
    file.write(report_content)
    
print("Success! Check your folder for the ultimate 'final_developer_report.md' file. 🚀")