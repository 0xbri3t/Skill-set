"""Check that every skill is well formed and listed in the README and the plugin marketplace."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")


def check_skill(folder: Path) -> list[str]:
    """Return the problems found inside one skill folder."""
    text = (folder / "SKILL.md").read_text()
    front = re.match(r"---\n(.*?)\n---\n", text, re.DOTALL)
    if not front:
        return ["SKILL.md has no frontmatter"]
    fields = dict(re.findall(r"^(\w[\w-]*): *(.*)$", front[1], re.MULTILINE))
    problems = []
    if fields.get("name") != folder.name or not NAME.fullmatch(folder.name):
        problems.append("name must match the folder, in lowercase with hyphens")
    if not 1 <= len(fields.get("description", "")) <= 1024:
        problems.append("description must be on one line, 1 to 1024 characters")
    if not fields.get("description", "").startswith("Use when "):
        problems.append("description must start with 'Use when'")
    for file in folder.rglob("*.md"):
        body = file.read_text()
        if re.search(r"/(Users|home)/\w", body):
            problems.append(f"{file.name} contains a local file path")
        if re.search(r"https?://", body):
            problems.append(f"{file.name} links outside the skill")
        lines = body.count("\n")
        if lines > 500:
            problems.append(f"{file.name} has {lines} lines, more than 500")
        if lines > 100 and file.name != "SKILL.md" and "\n## Contents\n" not in body:
            problems.append(f"{file.name} has more than 100 lines and no '## Contents'")
        for link in re.findall(r"\]\((?!\w+:|#)([^)#\s]+)", body):
            if not (file.parent / link).exists():
                problems.append(f"{file.name} links to missing {link}")
    return problems


def check_library(root: Path) -> list[str]:
    """Return every problem in the library, each with the path it belongs to."""
    skills = {
        f"skills/{p.parent.parent.name}/{p.parent.name}" for p in root.glob("skills/*/*/SKILL.md")
    }
    problems = [f"{s}: {p}" for s in sorted(skills) for p in check_skill(root / s)]
    problems += [
        f"{p.relative_to(root)}: must be at skills/<category>/<skill-name>/SKILL.md"
        for p in root.glob("skills/**/SKILL.md")
        if str(p.parent.relative_to(root)) not in skills
    ]
    readme = set(re.findall(r"\((skills/[^)]+)/SKILL\.md\)", (root / "README.md").read_text()))
    plugins = json.loads((root / ".claude-plugin/marketplace.json").read_text())["plugins"]
    listed = {(p["name"], path.removeprefix("./")) for p in plugins for path in p["skills"]}
    expected = {(s.split("/")[1], s) for s in skills}
    problems += [f"{s}: not in the README" for s in sorted(skills - readme)]
    problems += [f"{s}: in the README but does not exist" for s in sorted(readme - skills)]
    problems += [f"{s}: not in the '{c}' plugin" for c, s in sorted(expected - listed)]
    problems += [f"{s}: wrongly listed in the '{c}' plugin" for c, s in sorted(listed - expected)]
    return problems if skills else ["no skills found"]


if __name__ == "__main__":
    found = check_library(ROOT)
    print("\n".join(found) or "All skills OK")
    sys.exit(bool(found))
