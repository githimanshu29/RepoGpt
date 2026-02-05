import os
import json
from collections import defaultdict

# ----------------------------------------
# STRUCTURE AGENT (DUAL OUTPUT)
# ----------------------------------------

class StructureAgent:

    FRONTEND_HINTS = {"frontend", "client", "ui", "web", "app"}
    BACKEND_HINTS = {"backend", "server", "api", "services"}

    # ----------------------------------------

    def build_tree(self, root_path, stats):
        node = {
            "name": os.path.basename(root_path),
            "type": "folder",
            "files": [],
            "children": [],
            "file_count": 0
        }

        try:
            items = os.listdir(root_path)
        except:
            return None

        for item in items:
            if item.startswith("."):
                continue

            item_path = os.path.join(root_path, item)

            if os.path.isdir(item_path):
                child = self.build_tree(item_path, stats)
                if child:
                    node["children"].append(child)
                    node["file_count"] += child["file_count"]

            else:
                ext = os.path.splitext(item)[1]
                stats["languages"][ext] += 1
                stats["total_files"] += 1

                node["files"].append(item)
                node["file_count"] += 1

        return node

    # ----------------------------------------

    def detect_frontend_backend(self, structure):
        frontend = set()
        backend = set()

        def traverse(node):
            name = node["name"].lower()

            if name in self.FRONTEND_HINTS:
                frontend.add(node["name"])

            if name in self.BACKEND_HINTS:
                backend.add(node["name"])

            for child in node.get("children", []):
                traverse(child)

        traverse(structure)
        return list(frontend), list(backend)

    # ----------------------------------------
    # VIEW 1 → FULL TREE WITH FILES
    # ----------------------------------------

    def print_full_tree(self, node, depth=0):
        indent = "  " * depth
        output = f"{indent}- {node['name']}/\n"

        for file in node["files"]:
            output += f"{indent}  - {file}\n"

        for child in node["children"]:
            output += self.print_full_tree(child, depth + 1)

        return output

    # ----------------------------------------
    # VIEW 2 → ONLY FOLDERS + FILE COUNTS
    # ----------------------------------------

    def print_folder_counts(self, node, depth=0):
        indent = "  " * depth
        output = f"{indent}- {node['name']} ({node['file_count']} files)\n"

        for child in node["children"]:
            output += self.print_folder_counts(child, depth + 1)

        return output

    # ----------------------------------------

    def run(self, repo_path):

        stats = {
            "languages": defaultdict(int),
            "total_files": 0
        }

        structure = self.build_tree(repo_path, stats)
        frontend, backend = self.detect_frontend_backend(structure)

        # Save raw tree
        with open(os.path.join(repo_path, "structure.json"), "w", encoding="utf-8") as f:
            json.dump(structure, f, indent=2)

        # Save summary
        summary = {
            "frontend_folders": frontend,
            "backend_folders": backend,
            "total_files": stats["total_files"],
            "languages": dict(stats["languages"])
        }

        with open(os.path.join(repo_path, "structure_summary.json"), "w", encoding="utf-8") as f:
            json.dump(summary, f, indent=2)

        # ---------------- PRINT ----------------

        print("\n📂 FULL FOLDER + FILE TREE\n")
        print(self.print_full_tree(structure))

        print("\n📁 FOLDER FILE COUNTS\n")
        print(self.print_folder_counts(structure))

        print("\n📊 LANGUAGE DISTRIBUTION\n")
        for lang, count in summary["languages"].items():
            print(f"{lang or 'no_ext'} : {count}")

        print("\n🧭 FRONTEND FOLDERS:", frontend)
        print("🧭 BACKEND FOLDERS:", backend)

        print("\n✅ Structure Agent Finished")


# ----------------------------------------

if __name__ == "__main__":
    agent = StructureAgent()
   


# python 2_structure_agent.py