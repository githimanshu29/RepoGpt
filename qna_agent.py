import os

from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_chroma import Chroma


from dotenv import load_dotenv
load_dotenv()

# -----------------------------------
# LANGCHAIN Q&A AGENT (MODERN PIPELINE)
# -----------------------------------

class QAAgentLangChain:

    def __init__(self,repo_name):

        # Embeddings
        self.embeddings = SentenceTransformerEmbeddings(
            model_name="all-MiniLM-L6-v2"
        )

        # Load vector DB
        self.vectordb = Chroma(
    collection_name=f"repo_{repo_name}",
    persist_directory="./vector_db",
    embedding_function=self.embeddings
)


        self.retriever = self.vectordb.as_retriever(search_kwargs={"k": 5})

        # Gemini LLM
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            google_api_key=os.getenv("GEMINI_API_KEY"),
            temperature=0.2
        )

        # Prompt
        self.prompt = ChatPromptTemplate.from_template("""
You are a senior software engineer.

Use the following code context to answer.

Context:
{context}

Question:
{question}

Explain clearly.
""")

        # RAG Chain (new style)
        self.chain = (
            {
                "context": self.retriever,
                "question": RunnablePassthrough()
            }
            | self.prompt
            | self.llm
            | StrOutputParser()
        )

    # -----------------------------------

    def ask(self, question):

    # --- Detect filename in question ---
     filename = None
     words = question.lower().split()

     for w in words:
        if w.endswith(".ts") or w.endswith(".js") or w.endswith(".tsx") or w.endswith(".py"):
            filename = w
            break

    # --- If filename mentioned, filter by file ---
     if filename:
        docs = self.vectordb.similarity_search(question, k=20)

        docs = [
          d for d in docs
          if filename.lower() in d.metadata.get("file", "").lower()
]

        if len(docs) == 0:
            docs = self.vectordb.similarity_search(question, k=8)

        context = "\n\n".join(d.page_content for d in docs)

        prompt = f"""
You are a senior software engineer.

Use ONLY the following code context.

<context>
{context}
</context>

Explain the file {filename} clearly.
"""

        return self.llm.invoke(prompt).content

    # --- Otherwise normal RAG ---
     return self.chain.invoke(question)
 


# -----------------------------------
# TEST RUN
# -----------------------------------
import os

if __name__ == "__main__":

    repos_dir = "repos"

    if not os.path.exists(repos_dir):
        print("No repos folder found.")
        exit()

    repos = [d for d in os.listdir(repos_dir)
             if os.path.isdir(os.path.join(repos_dir, d))]

    if not repos:
        print("No repositories indexed yet.")
        exit()

    print("\nAvailable Repositories:")
    for i, r in enumerate(repos, start=1):
        print(f"{i}. {r}")

    repo_name = input("\nEnter repo name to chat with: ").strip()

    if repo_name not in repos:
        print("Invalid repo name.")
        exit()

    agent = QAAgentLangChain(repo_name)

    while True:
        q = input("\nAsk Repo > ")

        if q.lower() == "exit":
            break

        answer = agent.ask(q)
        print("\n🤖", answer)


