# import os
# import json
# import chromadb

# from sentence_transformers import SentenceTransformer

# # -----------------------------------
# # EMBEDDING AGENT
# # -----------------------------------

# class EmbeddingAgent:

#     def __init__(self):
#         self.model = SentenceTransformer("all-MiniLM-L6-v2")

#         self.client = chromadb.PersistentClient(path="./vector_db")


#         self.collection = self.client.get_or_create_collection(
#             name="repo_chunks"
#         )

#     # -----------------------------------

#     def run(self, repo_path):

#         chunks_path = os.path.join(repo_path, "chunks.json")

#         if not os.path.exists(chunks_path):
#             print("❌ chunks.json not found")
#             return

#         with open(chunks_path, "r", encoding="utf-8") as f:
#             chunks = json.load(f)

#         texts = [c["text"] for c in chunks]
#         metadatas = [{"file": c["file"]} for c in chunks]
#         ids = [str(i) for i in range(len(chunks))]

#         print("🔮 Generating embeddings...")
#         embeddings = self.model.encode(texts).tolist()

#         self.collection.add(
#             documents=texts,
#             embeddings=embeddings,
#             metadatas=metadatas,
#             ids=ids
#         )

        


#         print("✅ Embeddings stored in vector database")
#         print(f"📦 Total vectors: {len(ids)}")


# # -----------------------------------
# # TEST RUN
# # -----------------------------------

# if __name__ == "__main__":
#     agent = EmbeddingAgent()
#     agent.run("repos/ChatApp.git")

import os
import json
import chromadb
from sentence_transformers import SentenceTransformer

# -----------------------------------
# EMBEDDING AGENT
# -----------------------------------

class EmbeddingAgent:

    def __init__(self,repo_name):
        self.repo_name=repo_name
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

        # ✅ MUST USE PersistentClient
        self.client = chromadb.PersistentClient(path="./vector_db")

        self.collection = self.client.get_or_create_collection(
            name=f"repo_{self.repo_name}"
            #   name="repo_chunks"
        )

    # -----------------------------------

    def run(self, repo_path): ##here if error remove reponame

        chunks_path = os.path.join(repo_path, "chunks.json")

        if not os.path.exists(chunks_path):
            print("❌ chunks.json not found")
            return

        with open(chunks_path, "r", encoding="utf-8") as f:
            chunks = json.load(f)

        texts = [c["text"] for c in chunks]
        metadatas = [{"file": c["file"]} for c in chunks]
        ids = [str(i) for i in range(len(chunks))]

        print("🔮 Generating embeddings...")
        embeddings = self.model.encode(texts)

        self.collection.add(
            documents=texts,
            embeddings=embeddings,
            metadatas=metadatas,
            ids=ids
        )

        print("✅ Embeddings stored in vector database")
        print(f"📦 Total vectors: {len(ids)}")


# -----------------------------------
# TEST RUN
# -----------------------------------

if __name__ == "__main__":
    agent = EmbeddingAgent("test_repo")
    
    # python 5_embedding_agent.py
