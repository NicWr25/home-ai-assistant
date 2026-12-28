"""Map PR paths to checks. Only emit fixed names into GitHub Actions outputs."""

import os
import subprocess
import sys

COMPONENTS = {
    "backend/": "backend",
    "inference/": "inference",
    "admin-web/": "admin-web",
    "clients/macos/": "macos",
    "clients/esp32/": "esp32",
}
SUITES = {
    "backend-inference": {"backend", "inference"},
    "backend-admin": {"backend", "admin-web"},
    "backend-macos": {"backend", "macos"},
    "backend-esp32": {"backend", "esp32"},
    "conversation": {"backend", "inference", "macos", "esp32"},
    "administration": {"backend", "admin-web"},
}


def select(paths):
    components = set()
    docs = False
    all_suites = False
    for path in paths:
        if path.lower().endswith(".md") or path.startswith("docs/"):
            docs = True
        if path.startswith("tests/"):
            all_suites = True
            continue
        for prefix, name in COMPONENTS.items():
            if path.startswith(prefix):
                components.add(name)
                break
        else:
            # Shared or unfamiliar paths may affect any consumer.
            if not (path.lower().endswith(".md") or path.startswith("docs/")):
                components.update(COMPONENTS.values())
                docs = True

    suites = {name for name, deps in SUITES.items() if all_suites or deps & components}
    return docs, components, suites


def changed_paths(base, head):
    # Treat renames as delete + add to cover both owners. NUL protects unusual names.
    raw = subprocess.check_output([
        "git", "diff", "--no-renames", "--name-only", "-z", "--end-of-options",
        f"{base}...{head}", "--",
    ])
    return [os.fsdecode(path) for path in raw.split(b"\0") if path]


if __name__ == "__main__":
    docs, components, suites = select(changed_paths(*sys.argv[1:]))
    print(f"docs={str(docs).lower()}")
    print("components=" + ",".join(sorted(components)))
    print("suites=" + ",".join(sorted(suites)))
