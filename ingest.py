import os
from github import Github

def build_repo_map(repo_name, token=None, branch="main"):
    """
    Fetches a complete repository structure in a single API call.
    This map can be fed to an LLM to help it navigate the codebase.
    """
    # Initialize with a Personal Access Token (PAT) for a 5,000 req/hr rate limit
    g = Github(token) if token else Github()
    
    print(f"Connecting to {repo_name}...")
    repo = g.get_repo(repo_name)
    
    # Get the SHA of the latest commit on the target branch
    branch_ref = repo.get_branch(branch)
    tree_sha = branch_ref.commit.sha
    
    # Fetch the entire tree recursively in one go
    git_tree = repo.get_git_tree(tree_sha, recursive=True)
    
    repo_map = []
    
    for element in git_tree.tree:
        if element.type == "tree":
            repo_map.append(f"📁 {element.path}/")
        elif element.type == "blob":
            # Optional: Filter by extension here to ignore assets/images
            # if element.path.endswith(('.py', '.cpp', '.java', '.js')):
            repo_map.append(f"📄 {element.path}")
            
    return repo_map

if __name__ == "__main__":
    # It is best practice to store your token in an environment variable
    GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN", "YOUR_GITHUB_TOKEN")
    
    # Example: Mapping a popular repository
    TARGET_REPO = "psf/requests" 
    
    try:
        structure = build_repo_map(TARGET_REPO, token=GITHUB_TOKEN)
        
        print(f"Successfully mapped {len(structure)} files and folders.\n")
        
        # Print the first 20 items to verify the structure
        for path in structure[:20]:
            print(path)
            
    except Exception as e:
        print(f"Error fetching repository: {e}")