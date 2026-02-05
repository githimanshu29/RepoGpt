import chromadb

client = chromadb.PersistentClient(path="./vector_db")
collection = client.get_or_create_collection(name="repo_chunks")

print("Total vectors stored:", collection.count())

results = collection.get(limit=3)

for i in range(len(results["documents"])):
    print("\n--- SAMPLE", i + 1, "---")
    print("File:", results["metadatas"][i]["file"])
    print("Text:", results["documents"][i][:300])
