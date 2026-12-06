#!/usr/bin/env python3
"""Check a CompBio Skills tree without network access or optional dependencies."""

from collections import Counter
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
LAYERS = {"scientific": "skills"}
ALLOWED_DIRS = {".github", "assets", "citations", "docs", "navigation", "references", "skills", "scripts"}
ALLOWED_EXTENSIONS = {".cff", ".json", ".md", ".py", ".svg", ".yml"}
PRIVATE_PATTERNS = {
    "personal email": re.compile(r"[\w.%+-]+@[\w.-]+\.[A-Za-z]{2,}"),
    "deployment path": re.compile(r"(?<![\w/])/(?:Users|home|project|scratch)/[\w.-]+/"),
    "scheduler record": re.compile(r"\b(?:job|slurm)\s*[:#=-]?\s*\d{6,}\b", re.IGNORECASE),
    "private key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "credential token": re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{25,}|AKIA[A-Z0-9]{16})\b"),
}
MARKDOWN_LINKS = (
    re.compile(r"!?\[[^\]\n]*\]\(\s*(?:<([^>\n]+)>|([^\s)]+))"),
    re.compile(r"^ {0,3}\[[^\]\n]+\]:\s*(?:<([^>\n]+)>|(\S+))", re.MULTILINE),
)
MARKDOWN_FENCES = re.compile(r"^```[^\n]*\n.*?^```[^\n]*", re.DOTALL | re.MULTILINE)
DIARY_LEAK_RE = re.compile(
    r"\bthis wave\b|\bSLC6A8\b|repaired by CPU readback|No new [A-Za-z0-9-]+ (?:inference|run)",
    re.IGNORECASE,
)
BOILERPLATE_SEARCH_ALIASES = frozenset({
    "Additional decision checks",
    "Practical contract and result",
    "Applying the evidence to the requested task",
    "Practical result and retained limits",
    "Model and runtime details",
    "Release-sensitive decision checks",
    "Model details",
    "Decisions carried into this core",
    "Execution and evidence",
    "Applicable decision details",
    "Release-sensitive applicability review (2026-11-29)",
    "Version and method applicability through 2026-11-29",
})


class ExplicitAnchors(HTMLParser):
    """Read anchor IDs declared inline in Markdown."""

    def __init__(self):
        super().__init__()
        self.anchors = set()

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if attributes.get("id"):
            self.anchors.add(attributes["id"])


def markdown_links(content):
    return [next(value for value in groups if value) for pattern in MARKDOWN_LINKS for groups in pattern.findall(content)]


def read_json(relative_path):
    return json.loads((ROOT / relative_path).read_text(encoding="utf-8"))


def inventory(errors):
    files = {}
    for path in sorted(ROOT.rglob("*")):
        relative = path.relative_to(ROOT)
        if relative.parts[0] == ".git":
            continue
        if path.is_symlink():
            errors.append(f"Unexpected symlink {relative}")
            continue
        if path.is_dir():
            continue
        if len(relative.parts) > 1 and relative.parts[0] not in ALLOWED_DIRS:
            errors.append(f"Unexpected directory for {relative}")
        if path.name not in {".gitattributes", ".gitignore", "LICENSE"} and path.suffix not in ALLOWED_EXTENSIONS:
            errors.append(f"Unexpected file type {relative}")
            continue
        content = path.read_text(encoding="utf-8")
        for label, pattern in PRIVATE_PATTERNS.items():
            if pattern.search(content):
                errors.append(f"Possible {label} in {relative}")
        files[relative.as_posix()] = content
    return files


def check_entries(catalog, files, errors):
    columns = catalog["entries"]
    entries = {row["id"]: row for row in columns}
    expected_counts = Counter(entry["layer"] for entry in columns)
    if catalog["schema"] != 1 or len(entries) != len(columns):
        errors.append("Expected a schema-1 catalog with unique skill IDs")
    if catalog["counts"] != {"entries": len(columns), "layers": dict(expected_counts)}:
        errors.append("Catalog counts disagree with its entries")

    paths = set()
    for skill_id, entry in entries.items():
        relative_path = entry["path"]
        expected_prefix = LAYERS.get(entry["layer"], "") + "/"
        if entry["layer"] not in LAYERS or not relative_path.startswith(expected_prefix) or not relative_path.endswith(f"/{skill_id}/SKILL.md"):
            errors.append(f"Unexpected layer or path for {skill_id}")
        if relative_path in paths or relative_path not in files:
            errors.append(f"Missing or duplicate entrypoint for {skill_id}")
            continue
        paths.add(relative_path)
        lines = files[relative_path].splitlines()
        frontmatter = files[relative_path].split("---", maxsplit=2)
        name = re.search(r"^name:\s*([a-z0-9-]+)\s*$", frontmatter[1], re.MULTILINE) if len(frontmatter) == 3 else None
        if not lines or lines[0] != "---" or not name or name[1] != skill_id or entry["name"] != skill_id:
            errors.append(f"Skill ID and frontmatter name disagree for {skill_id}")
        if sha256((ROOT / relative_path).read_bytes()).hexdigest() != entry["sha256"]:
            errors.append(f"Entrypoint digest mismatch for {skill_id}")
        keywords = entry.get("keywords")
        if not isinstance(keywords, list) or not keywords or not all(isinstance(k, str) and k.strip() for k in keywords):
            errors.append(f"Missing or invalid keywords list for {skill_id}")
    if paths != {path for path in files if path.endswith("/SKILL.md")}:
        errors.append("Skill files and catalog entries are not in one-to-one correspondence")
    return entries


def check_skill_hygiene(entries, files, errors):
    """Enforce quality lint rules across all scientific SKILL.md files."""
    for skill_id, entry in sorted(entries.items()):
        content = files.get(entry["path"], "")
        parts = content.split("---", maxsplit=2)
        body = parts[2] if len(parts) == 3 else content
        body_no_code = MARKDOWN_FENCES.sub("", body)

        if "](SKILL.md)" in body_no_code:
            errors.append(f"Self-loop SKILL.md link in {skill_id}")
        if "[public source metadata](" in body_no_code:
            errors.append(f"Misdirected [public source metadata] link in {skill_id}")
        if len(re.findall(r"citations/by-skill/[a-z0-9-]+\.md", body_no_code)) > 1:
            errors.append(f"Duplicate per-skill citation link in {skill_id}")
        if DIARY_LEAK_RE.search(body_no_code):
            errors.append(f"Authoring diary or private target leak in {skill_id}")

        # Check empty H2 sections and >800-char prose lines
        lines = body_no_code.splitlines()
        for idx, line in enumerate(lines):
            if line.startswith("## "):
                nxt = idx + 1
                while nxt < len(lines) and not lines[nxt].strip():
                    nxt += 1
                if nxt >= len(lines) or lines[nxt].startswith("#") or lines[nxt].strip().startswith("[Usage and qualification]("):
                    errors.append(f"Empty H2 section '{line.strip()}' in {skill_id}")
            if len(line) > 800 and not line.strip().startswith("|"):
                errors.append(f"Prose line exceeds 800 chars ({len(line)}) in {skill_id}")

        # Check top-level numbered lists do not skip numbers
        nums = [int(m.group(1)) for m in re.finditer(r"^(\d+)\.\s+", body_no_code, re.MULTILINE)]
        expected = 1
        for num in nums:
            if num == 1:
                expected = 2
            elif num == expected:
                expected += 1
            else:
                errors.append(f"Broken numbered list sequence {nums} in {skill_id}")
                break


def check_indexes(entries, files, errors):
    workflows = read_json("navigation/workflows.json")["workflows"]
    workflow_ids = {workflow["id"] for workflow in workflows}
    if len(workflow_ids) != len(workflows):
        errors.append("Workflow IDs must be unique")
    for workflow in workflows:
        selected = set()
        for layer in LAYERS:
            ids = workflow[f"{layer}_skill_ids"]
            selected.update(ids)
            if any(skill not in entries or entries[skill]["layer"] != layer for skill in ids):
                errors.append(f"Workflow {workflow['id']} contains an unknown or wrong-layer skill")
        if any(not set(branch["skill_ids"]).issubset(selected) for branch in workflow["branches"]):
            errors.append(f"Workflow {workflow['id']} has a branch outside its declared members")

    for filename, key in (("navigation/skills.json", "skills"), ("navigation/qualification.json", "entries")):
        indexed = read_json(filename)[key]
        if len(indexed) != len(entries) or {row["id"] for row in indexed} != set(entries):
            errors.append(f"Skill IDs disagree in {filename}")
        for row in indexed:
            if row["id"] in entries and row["path"] != entries[row["id"]]["path"]:
                errors.append(f"Outdated path for {row['id']} in {filename}")
            if filename == "navigation/skills.json":
                bad_aliases = [a for a in row.get("search_aliases", []) if a in BOILERPLATE_SEARCH_ALIASES]
                if bad_aliases:
                    errors.append(f"Boilerplate heading alias {bad_aliases} for {row['id']} in {filename}")

    sources = {source["id"] for source in read_json("citations/sources.json")["sources"]}
    per_skill = read_json("citations/skills.json")["skills"]
    if len(per_skill) != len(entries) or {row["skill_id"] for row in per_skill} != set(entries):
        errors.append("Per-skill citations disagree with catalog IDs")
    for row in per_skill:
        if row["citation_file"] not in files or not set(row["source_ids"]).issubset(sources):
            errors.append(f"Missing citation file or source record for {row['skill_id']}")

    review_entries = read_json("citations/refinement-review.json")["entries"]
    if len(review_entries) != len(entries) or {row["id"] for row in review_entries} != set(entries):
        errors.append("Material review IDs disagree with the catalog")
    for row in review_entries:
        if row["id"] in entries and row["method_status"] != entries[row["id"]]["qualification"]["material_source_review"]:
            errors.append(f"Material review status and catalog disagree for {row['id']}")
        if any(reading["scientific_skill"] not in entries for reading in row["shared_source_references"]):
            errors.append(f"Unrecognized skill in shared source references for {row['id']}")

    tree_links = markdown_links(MARKDOWN_FENCES.sub("", files["TREE.md"]))
    tree_paths = Counter(link for link in tree_links if link.endswith("/SKILL.md"))
    if tree_paths != Counter(entry["path"] for entry in entries.values()):
        errors.append("The Markdown skill catalog must link to every catalogued skill exactly once")

    guides = read_json("navigation/references.json")["entries"]
    for row in guides:
        path = row["path"]
        if path not in files or sha256((ROOT / path).read_bytes()).hexdigest() != row["sha256"]:
            errors.append(f"Missing or mismatched shared guide {path}")
    return len(workflows)


def markdown_anchors(content):
    parser = ExplicitAnchors()
    parser.feed(content)
    seen = Counter()
    for heading in re.findall(r"^#{1,6}\s+(.+)$", content, re.MULTILINE):
        heading = re.sub(r"\[([^]]*)\]\([^)]*\)", r"\1", heading)
        heading = re.sub(r"<[^>]*>", "", heading).casefold()
        slug = re.sub(r"[^\w\s-]", "", heading).strip().replace(" ", "-")
        parser.anchors.add(f"{slug}-{seen[slug]}" if seen[slug] else slug)
        seen[slug] += 1
    return parser.anchors


def check_local_links(files, errors):
    anchors = {}
    check_count = 0
    for relative_path, content in files.items():
        path = Path(relative_path)
        if path.suffix != ".md":
            continue
        content = MARKDOWN_FENCES.sub("", content)
        anchors[relative_path] = markdown_anchors(content)
        for link in markdown_links(content):
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            target = (ROOT / path.parent / unquote(url.path)).resolve() if url.path else ROOT / path
            check_count += 1
            if not target.is_relative_to(ROOT) or target.relative_to(ROOT).as_posix() not in files:
                errors.append(f"Missing or out-of-tree link in {path}: {link}")
                continue
            fragment = unquote(url.fragment)
            if fragment:
                target_name = target.relative_to(ROOT).as_posix()
                if target_name not in anchors:
                    target_content = files[target_name]
                    anchors[target_name] = markdown_anchors(MARKDOWN_FENCES.sub("", target_content))
                if fragment not in anchors[target_name]:
                    errors.append(f"Missing link anchor in {path}: {link}")
    return check_count


def main():
    errors = []
    try:
        files = inventory(errors)
        entries = check_entries(read_json("catalog.json"), files, errors)
        check_skill_hygiene(entries, files, errors)
        workflows = check_indexes(entries, files, errors)
        links = check_local_links(files, errors)
    except (KeyError, OSError, UnicodeError, ValueError, TypeError) as error:
        print(f"Unable to validate library: {error}", file=sys.stderr)
        return 1
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print(f"Validated {len(entries)} skills, {workflows} workflows, {links} local links, and {len(files)} files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
