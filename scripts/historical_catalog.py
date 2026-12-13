#!/usr/bin/env python3
"""Read-only Git provenance catalog. Never executes or reads historical file payloads."""
import argparse
import json
import os
from pathlib import Path
import subprocess

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", default=".")
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    def git(*args_, input=None):
        return subprocess.run(
            ["git", "--no-replace-objects", "-C", args.repo, *args_],
            input=input, stdout=subprocess.PIPE, check=True,
            env={**os.environ, "GIT_OPTIONAL_LOCKS": "0"},
        ).stdout
    def rows(name, records):
        count = 0
        with (out / name).open("w", encoding="utf-8") as f:
            for record in records:
                f.write(json.dumps(record, ensure_ascii=True, sort_keys=True) + "\n")
                count += 1
        return count
    refs = git("for-each-ref", "--format=%(objectname) %(refname)").splitlines()
    ref_count = rows("refs.jsonl", ({"oid": r.split(b" ",1)[0].decode(), "ref": r.split(b" ",1)[1].decode("utf-8","surrogateescape")} for r in refs))
    commits = git("log", "--all", "--format=%H %T %P").splitlines()
    commit_count = rows("commits.jsonl", ({"commit": v[0], "tree": v[1], "parents": v[2:]} for v in (r.decode().split() for r in commits)))
    ids = git("rev-list", "--objects", "--all", "--no-object-names")
    metadata = git("cat-file", "--batch-check=%(objectname) %(objecttype) %(objectsize)", input=ids).splitlines()
    objects = []
    for line in metadata:
        oid, kind, size = line.decode().split()
        objects.append({"oid":oid, "type":kind, "size":int(size)})
    object_count = rows("objects.jsonl", objects)
    children = {}
    def tree_edges():
        for obj in objects:
            if obj["type"] != "tree":
                continue
            for entry in git("ls-tree", "-z", obj["oid"]).split(b"\0"):
                if not entry:
                    continue
                meta, name = entry.split(b"\t",1)
                mode, kind, oid = meta.decode().split()
                name = name.decode("utf-8", "surrogateescape")
                children.setdefault(obj["oid"], []).append((mode, kind, oid, name))
                yield {"tree":obj["oid"], "mode":mode,"type":kind,"oid":oid,"name":name}
    edge_count = rows("tree-edges.jsonl", tree_edges())
    # Traverse every distinct commit root, retaining historical path aliases.
    # Cache tree/prefix pairs rather than dropping identical trees at different paths.
    def historical_paths():
        visited = set()
        emitted = set()
        stack = [(r.decode().split()[1], "") for r in commits]
        while stack:
            tree, prefix = stack.pop()
            if (tree, prefix) in visited:
                continue
            visited.add((tree, prefix))
            for mode, kind, oid, name in children.get(tree, ()):
                path = prefix + name
                if kind == "tree":
                    stack.append((oid, path + "/"))
                    continue
                key = (path, mode, kind, oid)
                if key in emitted:
                    continue
                emitted.add(key)
                parts = path.lower().split("/")
                tool_candidate = (
                    mode == "100755"
                    or any(p in {"tools", "bin", "scripts"} for p in parts[:-1])
                    or parts[-1].endswith((".sh", ".py", ".js", ".ts", ".ps1", ".bat", ".cmd", ".awk", ".pl", ".rb"))
                )
                yield {"path":path, "mode":mode, "type":kind, "oid":oid, "tool_candidate":tool_candidate}
    path_count = rows("historical-paths.jsonl", historical_paths())
    with (out / "historical-paths.jsonl").open(encoding="utf-8") as source:
        tool_count = rows("tool-paths.jsonl", (r for r in (json.loads(line) for line in source) if r["tool_candidate"]))
    summary = {"historical_paths":path_count,"tool_path_versions":tool_count,"schema":"broccoli-git-provenance-v1","refs":ref_count,"commits":commit_count,"objects":object_count,"tree_edges":edge_count,"scope":"reachable from local refs only; excludes untracked files, remote-only refs, submodule contents, LFS payloads and external artifacts","runtime_acceptance":"NOT_RUN"}
    (out / "summary.json").write_text(json.dumps(summary,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(summary,sort_keys=True))

if __name__ == "__main__":
    main()
