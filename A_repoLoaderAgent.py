import os
import shutil
from git import Repo  ## Allows Python to run: git clone, pull
import json
import stat

# -----------------------
# CONFIG
# -----------------------

BASE_REPO_DIR = "repos"  # base folder for pulled repos

IGNORED_FOLDERS = {
    ".git",
    "node_modules",
    "venv",
    "__pycache__",
    "dist",
    "build"
}

IGNORED_FILES = {
    ".env",
    ".DS_Store"
}

# -----------------------
# UTILITIES
# -----------------------

def is_ignored(path):
    name = os.path.basename(path)  ## gives name of file/folder eg app.js
    return name in IGNORED_FOLDERS or name in IGNORED_FILES


def remove_readonly(func, path, excinfo):
    os.chmod(path, stat.S_IWRITE)
    func(path)

# -----------------------
# REPO LOADER AGENT
# -----------------------

class RepoLoaderAgent:

    def clone_repo(self, repo_url):

        # https://github.com/user/project.git -> project.git
        repo_name = repo_url.rstrip("/").split("/")[-1]

        # this line puts repo_name folder into Base_repo_dir folder
        target_path = os.path.join(BASE_REPO_DIR, repo_name)

        # If repo already exists, delete it safely
        if os.path.exists(target_path):
            shutil.rmtree(target_path, onerror=remove_readonly)

        print("📥 Cloning repository...")
        Repo.clone_from(repo_url, target_path)  ## clones repo into desired folder

        return target_path, repo_name


    def clean_repo(self, repo_path):
        print("🧹 Cleaning unwanted files...")
        for root, dirs, files in os.walk(repo_path):
            dirs[:] = [d for d in dirs if d not in IGNORED_FOLDERS]
            for file in files:
                if file in IGNORED_FILES:
                    os.remove(os.path.join(root, file))


    def extract_files(self, repo_path):
        file_records = []

        for root, dirs, files in os.walk(repo_path):
            dirs[:] = [d for d in dirs if d not in IGNORED_FOLDERS]

            for file in files:
                full_path = os.path.join(root, file)
                rel_path = os.path.relpath(full_path, repo_path)

                try:
                    with open(full_path, "r", encoding="utf-8") as f:
                        content = f.read()
                except:
                    continue

                file_records.append({
                    "file": rel_path,
                    "size": len(content),
                    "extension": os.path.splitext(file)[1],
                    "content": content
                })

        return file_records


    def save_manifest(self, repo_name, records):

        manifest_path = os.path.join(
            BASE_REPO_DIR,
            repo_name,
            "repo_manifest.json"
        )

        with open(manifest_path, "w", encoding="utf-8") as f:
            json.dump(records, f, indent=2)

        print(f"✅ Manifest saved → {manifest_path}")


    def run(self, repo_url):

        os.makedirs(BASE_REPO_DIR, exist_ok=True)

        path, name = self.clone_repo(repo_url)
        self.clean_repo(path)
        records = self.extract_files(path)
        self.save_manifest(name, records)

        print(f"🎉 Repo Loader Agent Finished: {len(records)} files extracted")


# -----------------------
# TEST RUN
# -----------------------

if __name__ == "__main__":
    agent = RepoLoaderAgent()


# python 1_repoLoaderAgent.py