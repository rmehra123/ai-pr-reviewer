from groq import Groq
import os

# 1. SETUP YOUR KEY
# Use the same Groq API key you generated earlier
GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "YOUR_GROQ_API_KEY")

# Initialize the Groq client
client = Groq(api_key=GROQ_API_KEY)

# 2. THE MESSY CODE
messy_code = """
def calc(a,b,op):
    if op == '+':
        return a+b
    if op == '-':
        return a-b
    if op == '*':
        return a*b
"""

print("Sending messy code to Groq (Qwen 3.6 27B) for refactoring...\n")

# 3. THE AI REFACTORING TASK
response = client.chat.completions.create(
    # Using the powerful Qwen model available on Groq's free tier
    model="qwen/qwen3.6-27b",
    messages=[
        {
            "role": "system", 
            "content": "You are a Senior Python Developer. Refactor the user's messy code. Make it professional, add type hints, add error handling for unsupported operations, and include a brief docstring. Output ONLY the Python code, no conversational text."
        },
        {
            "role": "user", 
            "content": messy_code
        }
    ],
    # Enforcing 'thinking mode' for deep reasoning on the refactor
    extra_body={"reasoning_effort": "default"}
)

print("=== REFACTORED CODE ===")
print(response.choices[0].message.content)