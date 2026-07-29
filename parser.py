import tree_sitter_python
from tree_sitter import Language, Parser

# 1. Teach Tree-sitter how to read Python
PY_LANGUAGE = Language(tree_sitter_python.language())
parser = Parser(PY_LANGUAGE)

# 2. Here is some fake code we want to analyze
# Notice the 'b' before the quotes—Tree-sitter reads raw bytes!
sample_code = b"""
import os

class AIAnalyzer:
    def __init__(self):
        self.is_ready = True

    def fetch_files(self, repo_name):
        print("Fetching...")

def standalone_helper():
    pass
"""

# 3. Parse the code into an Abstract Syntax Tree (AST)
tree = parser.parse(sample_code)

# 4. Create a function to hunt for specific structures
def extract_skeleton(node):
    # If we find a class or function, print its name!
    if node.type in ['class_definition', 'function_definition']:
        for child in node.children:
            if child.type == 'identifier':
                # Decode the raw bytes back into normal text
                name = child.text.decode('utf8')
                print(f"Found {node.type}: {name}")
                break # Move on after finding the name
    
    # Keep digging deeper into the code
    for child in node.children:
        extract_skeleton(child)

print("Analyzing code structure...\n")
extract_skeleton(tree.root_node)