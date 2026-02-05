import json
import os
from langchain_text_splitters import RecursiveCharacterTextSplitter

# -----------------------------------
# LANGCHAIN CHUNKING AGENT
# -----------------------------------

class ChunkingAgent:

    def __init__(self):
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=800,
            chunk_overlap=100
        )

    # -----------------------------------

    def run(self, repo_path):

        manifest_path = os.path.join(repo_path, "repo_manifest.json")

        if not os.path.exists(manifest_path):
            print("❌ repo_manifest.json not found")
            return

        with open(manifest_path, "r", encoding="utf-8") as f:
            records = json.load(f)

        all_chunks = []

        for record in records:
            splits = self.splitter.split_text(record["content"])

            for i, chunk in enumerate(splits):
                all_chunks.append({
                    "file": record["file"],
                    "chunk_id": i,
                    "text": chunk
                })

        output_path = os.path.join(repo_path, "chunks.json")

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(all_chunks, f, indent=2)

        print(f"✅ LangChain chunks saved → {output_path}")
        print(f"📦 Total chunks created: {len(all_chunks)}")


# -----------------------------------
# TEST RUN
# -----------------------------------

if __name__ == "__main__":
    agent = ChunkingAgent()
   
# python 4_chunking_agent.py