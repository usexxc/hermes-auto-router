import os
import re
import json
import argparse

def main():
    parser = argparse.ArgumentParser(description="Sync and compress local Hermes skills.")
    parser.add_argument("--skills-dir", default="~/.hermes/skills", help="Path to your skills directory")
    args = parser.parse_args()

    skills_dir = os.path.expanduser(args.skills_dir)
    router_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    compressed_dir = os.path.join(router_dir, "compressed")

    os.makedirs(compressed_dir, exist_ok=True)

    def compress_skill(file_path):
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()

        name_match = re.search(r'^name:\s*(.+)$', content, re.MULTILINE)
        desc_match = re.search(r'^description:\s*(.+)$', content, re.MULTILINE)
        
        name = name_match.group(1).strip().strip('"') if name_match else os.path.basename(os.path.dirname(file_path))
        desc = desc_match.group(1).strip().strip('"') if desc_match else ""

        headers = re.findall(r'^##+\s*(.+)$', content, re.MULTILINE)
        
        compressed = f"## {name}
- {desc}
"
        if headers:
            actionable = [h for h in headers if not any(x in h.lower() for x in ['setup', 'example', 'reference', 'command'])]
            for h in actionable[:8]:
                compressed += f"- {h}
"
                
        return name, compressed

    all_skills_index = {}
    processed_count = 0

    print(f"Scanning {skills_dir}...")
    for root, dirs, files in os.walk(skills_dir):
        if "SKILL.md" in files and "auto-router" not in root:
            file_path = os.path.join(root, "SKILL.md")
            try:
                name, compressed_text = compress_skill(file_path)
                safe_name = re.sub(r'[^a-z0-9]', '-', name.lower())
                with open(os.path.join(compressed_dir, f"{safe_name}.rules"), 'w') as f:
                    f.write(compressed_text)
                    
                all_skills_index[name] = {
                    "path": os.path.relpath(root, skills_dir),
                    "file": f"{safe_name}.rules"
                }
                processed_count += 1
            except Exception as e:
                print(f"Error processing {file_path}: {e}")

    with open(os.path.join(router_dir, "index.json"), 'w') as f:
        json.dump(all_skills_index, f, indent=2)

    print(f"
✅ Successfully synced {processed_count} skills.")
    print(f"Index saved to: {os.path.join(router_dir, 'index.json')}")

if __name__ == "__main__":
    main()