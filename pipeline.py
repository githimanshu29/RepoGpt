from pathlib import Path

from A_repoLoaderAgent import RepoLoaderAgent
from B_structure_agent import StructureAgent
from C_code_reader_agent import CodeReaderAgent
from D_chunking_agent import ChunkingAgent
from E_embedding_agent import EmbeddingAgent

# --------------------------------------

def main():
    repo_url = input("\nEnter GitHub Repo URL: ").strip()

    if not repo_url:
        print("❌ Repo URL cannot be empty")
        return

    repo_name = repo_url.rstrip("/").split("/")[-1]
    repo_path = Path("repos") / repo_name

    print("\n🚀 Running Repo Loader Agent...")
    RepoLoaderAgent().run(repo_url)

    print("\n🧩 Running Structure Agent...")
    StructureAgent().run(str(repo_path))

    print("\n📖 Running Code Reader Agent...")
    CodeReaderAgent().run(str(repo_path))

    print("\n✂ Running Chunking Agent...")
    ChunkingAgent().run(str(repo_path))

    print("\n🧠 Running Embedding Agent...")
    EmbeddingAgent(repo_name).run(str(repo_path))

    print("\n✅ PIPELINE COMPLETE")
    print("Now run: python qna_agent.py")

# --------------------------------------

if __name__ == "__main__":
    main()
