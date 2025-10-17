import subprocess
from pathlib import Path

# Brug nuværende directory som projektmappe
PROJECT_DIR = Path.cwd()
REPO_NAME = PROJECT_DIR.name  # Repo-navnet = mappens navn

def git_push_to_github(public=True):
    """Initialiserer Git og pusher det nuværende directory som nyt GitHub-repo."""
    print(f"📁 Initialiserer Git i: {PROJECT_DIR}")
    print(f"🌐 Repo-navn: {REPO_NAME}")

    # Init repo og første commit
    subprocess.run(["git", "init"], cwd=PROJECT_DIR)
    subprocess.run(["git", "add", "."], cwd=PROJECT_DIR)
    subprocess.run(["git", "commit", "-m", f"Initial commit – {REPO_NAME}"], cwd=PROJECT_DIR)

    # Opret GitHub repo via CLI
    visibility = "--public" if public else "--private"
    subprocess.run([
        "gh", "repo", "create", REPO_NAME, visibility,
        "--source=.", "--remote=origin", "--push"
    ], cwd=PROJECT_DIR)

    print(f"✅ Repo '{REPO_NAME}' er nu online på din GitHub!")

if __name__ == "__main__":
    git_push_to_github()
