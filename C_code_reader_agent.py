import json
import os
import re

# ------------------------------------
# CODE READER AGENT
# ------------------------------------

class CodeReaderAgent:

    # -----------------------------

    def detect_language(self, filename):
        ext = os.path.splitext(filename)[1]
        return {
            ".js": "javascript",
            ".jsx": "javascript",
            ".py": "python",
            ".ts": "typescript",
            ".java": "java",
            ".cpp": "cpp"
        }.get(ext, "unknown")

    # -----------------------------

    def extract_functions_js(self, code):
        pattern = r"(?:function\s+(\w+)|const\s+(\w+)\s*=\s*\(|export\s+const\s+(\w+)\s*=\s*\()"
        matches = re.findall(pattern, code)
        return list({m[0] or m[1] or m[2] for m in matches})

    # -----------------------------

    def extract_classes(self, code):
        pattern = r"class\s+(\w+)"
        return re.findall(pattern, code)

    # -----------------------------

    def summarize_file(self, file_path, content):
        language = self.detect_language(file_path)

        if language == "javascript":
            functions = self.extract_functions_js(content)
        else:
            functions = []

        classes = self.extract_classes(content)

        summary = "Defines "

        if classes:
            summary += f"classes {', '.join(classes)}"

        if functions:
            summary += f" functions {', '.join(functions)}"

        if not classes and not functions:
            summary += "utility logic or configuration"

        return {
            "file": file_path,
            "language": language,
            "summary": summary,
            "functions": functions,
            "classes": classes
        }

    # -----------------------------

    def run(self, repo_path):

        manifest_path = os.path.join(repo_path, "repo_manifest.json")

        if not os.path.exists(manifest_path):
            print("❌ repo_manifest.json not found")
            return

        with open(manifest_path, "r", encoding="utf-8") as f:
            records = json.load(f)

        summaries = []

        for record in records:
            summaries.append(
                self.summarize_file(record["file"], record["content"])
            )

        output_path = os.path.join(repo_path, "code_summaries.json")

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(summaries, f, indent=2)

        print(f"✅ Code summaries saved → {output_path}")
        print(f"📄 Files analyzed: {len(summaries)}")


# ------------------------------------
# TEST RUN
# ------------------------------------

if __name__ == "__main__":
    agent = CodeReaderAgent()
    

    # python 3_code_reader_agent.py
