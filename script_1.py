
import zipfile
import os

files_to_zip = [
    ".cursorrules",
    ".env.example",
    ".gitignore",
    "README.md",
    "TODO.md",
    "package.json",
    "tsconfig.json",
    "config/agent.json",
    "config/tools.json",
    "docs/requirements.md",
    "docs/architecture.md",
    "docs/tools-and-skills.md",
    "docs/security.md",
    "docs/costs-and-models.md",
    "docs/journal.md",
]

with zipfile.ZipFile("miniclaw-starter.zip", "w", zipfile.ZIP_DEFLATED) as zf:
    for filepath in files_to_zip:
        # Store with miniclaw/ prefix so it extracts into a folder
        arcname = f"miniclaw/{filepath}"
        zf.write(filepath, arcname)

size = os.path.getsize("miniclaw-starter.zip")
print(f"✅ Created miniclaw-starter.zip ({size:,} bytes)")

with zipfile.ZipFile("miniclaw-starter.zip", "r") as zf:
    for info in zf.infolist():
        print(f"  {info.filename:45s} {info.file_size:>6,} bytes")
