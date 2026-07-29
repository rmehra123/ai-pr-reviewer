from groq import Groq
import os

# 1. Initialize the Groq client
# --- PASTE YOUR GROQ API KEY BELOW ---
GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "YOUR_GROQ_API_KEY")
client = Groq(api_key=GROQ_API_KEY)

# 2. The skeleton data we extracted from Phase 2
skeleton_data = "Found class_definition: AIAnalyzer. Found function_definition: __init__. Found function_definition: fetch_files. Found function_definition: standalone_helper."

# 3. Ask the ultra-fast Llama 3 model on Groq to analyze it
print("Sending skeleton to Groq's Brain...\n")

chat_completion = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are an expert AI codebase analyzer. Look at the following code structure and write a 1-sentence summary of what this file likely does."
        },
        {
            "role": "user",
            "content": skeleton_data
        }
    ],
    model="qwen/qwen3.6-27b", 
)

# 4. Print the AI's response
print("AI Analysis:")
print(chat_completion.choices[0].message.content)