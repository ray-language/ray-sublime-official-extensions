"""Writes the extension index's entry for an extension of this repository,
from its release: the files the release holds are downloaded and measured,
so the entry names exactly what was published.

    python3 tools/make_entry.py <id> <index clone> [<date>]

<id> is a folder of this repository, released as <id>-<version> (the
version its extension.json says) by the build workflow. The entry goes to
<index clone>/extensions/<id>.json, with that version first and the ones the
entry already had after it, and the release's screenshots (screenshot-*.png,
captioned by <id>/.screenshots/captions.json); then, in the index clone,
`python3 tools/build_index.py` and a pull request. Needs `gh`, signed in.
"""
import datetime
import hashlib
import json
import os
import subprocess
import sys
import tempfile

REPO = "ray-language/ray-sublime-official-extensions"
KEYS = ["macos-aarch64", "macos-x86_64", "linux-x86_64", "linux-aarch64", "windows-x86_64", "windows-aarch64"]

# What the editor filters by; the index takes these names only.
CATEGORIES = {
    "rayala.prettier": ["formatters"],
    "rayala.black": ["formatters"],
    "rayala.lint": ["linters"],
    "rayala.github": ["git", "agent"],
    "rayala.raylang": ["languages", "tools"],
    "rayala.sql": ["tools", "agent"],
    "rayala.sqlite": ["tools", "agent"],
    "rayala.redis": ["tools", "agent"],
    "rayala.todotree": ["tools", "agent"],
}


def main():
    ident, index = sys.argv[1], sys.argv[2]
    date = sys.argv[3] if len(sys.argv) > 3 else datetime.date.today().isoformat()
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    manifest = json.load(open(os.path.join(here, ident, "extension.json")))
    if manifest["id"] != ident:
        sys.exit("%s/extension.json says its id is %s" % (ident, manifest["id"]))
    version = manifest["version"]
    tag = "%s-%s" % (ident, version)
    base = "https://github.com/%s/releases/download/%s/" % (REPO, tag)

    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["gh", "release", "download", tag, "--repo", REPO, "--dir", tmp], check=True)

        def asset(name):
            data = open(os.path.join(tmp, name), "rb").read()
            return {"url": base + name, "sha256": hashlib.sha256(data).hexdigest(), "size": len(data)}

        names = set(os.listdir(tmp))
        artifacts = {}
        for key in KEYS:
            if "%s-%s.zip" % (tag, key) in names:
                artifacts[key] = asset("%s-%s.zip" % (tag, key))
        if tag + ".zip" in names:
            artifacts["any"] = asset(tag + ".zip")
        if not artifacts:
            sys.exit("the release %s holds no zips" % tag)
        if "any" not in artifacts and len(artifacts) != len(KEYS):
            sys.exit("the release %s has zips for %s only" % (tag, ", ".join(sorted(artifacts))))

        out = os.path.join(index, "extensions", ident + ".json")
        old = json.load(open(out)) if os.path.exists(out) else {}
        entry = {
            "id": ident,
            "name": manifest.get("name", ident),
            "description": manifest.get("description", ""),
            "publisher": "rayala",
            "homepage": "https://github.com/%s/tree/main/%s" % (REPO, ident),
            "categories": CATEGORIES.get(ident, ["tools"]),
        }
        if "icon.png" in names:
            entry["icon"] = asset("icon.png")
        elif "icon" in old:
            entry["icon"] = old["icon"]
        # The release's screenshots, in the order and with the captions
        # <id>/.screenshots/captions.json gives ({"file.png": "caption"});
        # the entry's own when the release has none.
        captions_file = os.path.join(here, ident, ".screenshots", "captions.json")
        captions = json.load(open(captions_file)) if os.path.exists(captions_file) else {}
        shots = []
        for name in list(captions) + sorted(n[len("screenshot-"):] for n in names if n.startswith("screenshot-")):
            if "screenshot-" + name in names and all(s["url"] != base + "screenshot-" + name for s in shots):
                shot = asset("screenshot-" + name)
                if captions.get(name):
                    shot["caption"] = captions[name]
                shots.append(shot)
        if shots:
            entry["screenshots"] = shots[:5]
        elif "screenshots" in old:
            entry["screenshots"] = old["screenshots"]
        if "README.md" in names:
            entry["readme"] = asset("README.md")
        elif "readme" in old:
            entry["readme"] = old["readme"]
        this = {
            "version": version,
            "engines": manifest.get("engines", {}).get("ray-sublime", "*"),
            "date": date,
            "permissions": manifest.get("permissions", []),
            "artifacts": artifacts,
        }
        entry["versions"] = [this] + [v for v in old.get("versions", []) if v.get("version") != version]

    with open(out, "w") as f:
        json.dump(entry, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print("%s: %s %s, %s" % (out, ident, version, ", ".join(sorted(artifacts))))


main()
